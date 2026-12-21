import base64
from django.http import Http404
from .guides import available, guardian_guide
from django.views.decorators.clickjacking import xframe_options_sameorigin
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Q
from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.cache import never_cache
from .models import Family, Attempt
from .forms import Upload, Transcript, Marking, suggestions
from .lesson import PACKS


def household(request):
    family = get_object_or_404(
        Family, Q(guardian=request.user) | Q(learner=request.user)
    )
    # PostgreSQL JSONB does not preserve object key order.
    for pack in family.lessons.values():
        order = pack.get("order", ["R2", "W2", "G2"])
        for name in ("questions", "points" if "points" in pack else "criteria"):
            pack[name] = {k: pack[name][k] for k in order}
    return family


@never_cache
@login_required
@transaction.atomic
def catalogue(request):
    family = household(request)
    parent = request.user == family.guardian
    if request.method == "POST":
        key = request.POST.get("lesson")
        if not parent or key not in PACKS:
            return HttpResponseForbidden()
        family = Family.objects.select_for_update().get(pk=family.pk)
        family.lessons.setdefault(key, PACKS[key])
        family.save(update_fields=["lessons"])
        return redirect("/")
    packs = {**PACKS, **family.lessons} if parent else family.lessons
    cards = []
    for key, pack in packs.items():
        latest = (
            family.attempt_set.filter(lesson=key)
            .defer("scan")
            .order_by("-number")
            .first()
        )
        cards.append(
            dict(
                key=key,
                pack=pack,
                assigned=key in family.lessons,
                has_guide=parent and key in family.lessons and available(key, pack),
                latest=latest,
                reviewed=latest and latest.reviews.exists(),
            )
        )
    cards.sort(
        key=lambda c: (
            not (parent and c["latest"] and not c["reviewed"]),
            not c["assigned"],
        )
    )
    return render(
        request, "catalogue.html", dict(cards=cards, parent=parent, family=family)
    )


@never_cache
@login_required
@transaction.atomic
def home(request, key):
    family = household(request)
    parent = request.user == family.guardian
    if key not in family.lessons:
        return HttpResponseForbidden()
    history = family.attempt_set.filter(lesson=key).defer("scan").order_by("-number")
    last = history.first()
    ready = not last or last.reviews.exists()
    number = last.number + 1 if last else 1
    questions = family.lessons[key]["questions"]
    upload = Upload(questions=questions, initial={"number": number})
    if request.method == "POST":
        if parent or not ready:
            return HttpResponseForbidden()
        upload = Upload(request.POST, request.FILES, questions=questions)
        if upload.is_valid():
            if number != upload.cleaned_data["number"]:
                return HttpResponse(status=409)
            typed = upload.cleaned_data["typed"]
            a, created = Attempt.objects.get_or_create(
                family=family,
                lesson=key,
                number=number,
                defaults={
                    "typed": typed,
                    "transcript": typed if len(typed) == len(questions) else {},
                    "scan": upload.cleaned_data["scan"],
                    "ocr": upload.cleaned_data["ocr"] or upload.embedded,
                },
            )
            if not created:
                return HttpResponse(status=409)
            return redirect(detail, pk=a.pk)
    return render(
        request,
        "home.html",
        dict(
            parent=parent,
            family=family,
            history=history,
            key=key,
            pack=family.lessons[key],
            has_guide=parent and available(key, family.lessons[key]),
            ready=ready,
            upload=upload,
            last=last,
        ),
    )


@never_cache
@login_required
def sheet(request, key):
    pack = household(request).lessons.get(key)
    if not pack:
        return HttpResponseForbidden()
    return render(
        request,
        "sheet.html",
        dict(pack=pack, passage=pack["passage"], questions=pack["questions"]),
    )


@never_cache
@login_required
def scan(request, pk):
    a = get_object_or_404(Attempt, pk=pk, family=household(request))
    if not a.scan:
        return HttpResponse(status=404)
    data = bytes(a.scan)
    if data.startswith(b"%PDF-"):
        response = HttpResponse(data, content_type="application/pdf")
        response["Content-Disposition"] = 'attachment; filename="Antwortblatt.pdf"'
        response["Content-Security-Policy"] = "sandbox"
        return response
    return HttpResponse(data, content_type="image/jpeg")


@never_cache
@login_required
@transaction.atomic
def detail(request, pk):
    family = household(request)
    parent = family.guardian == request.user
    a = get_object_or_404(
        Attempt.objects.select_for_update().defer("scan"), family=family, pk=pk
    )
    pack = family.lessons[a.lesson]
    questions = pack["questions"]
    guide = guardian_guide(request.user, family, a.lesson) if parent else None
    current = a.reviews.first()
    data = request.POST if request.method == "POST" else None
    form = None
    if parent:
        if not a.transcript:
            form = Transcript(
                data,
                questions={k: q for k, q in questions.items() if k not in a.typed},
                initial=suggestions(a.ocr, questions),
            )
        else:
            initial = {**current.marks, "feedback": current.feedback} if current else {}
            form = Marking(
                data,
                rubric=pack.get("criteria", {}),
                points=pack.get("points"),
                prompts=questions,
                guide_notes=guide["notes"] if guide else None,
                answers=a.transcript,
                override=bool(current),
                initial=initial,
            )
    if data is not None:
        if not parent:
            return HttpResponseForbidden()
        if data.get("stage") != ("mark" if a.transcript else "confirm"):
            return HttpResponse(status=409)
        if form.is_valid():
            values = form.cleaned_data
            if not a.transcript:
                a.transcript = {
                    k: a.typed[k] if k in a.typed else values[k] for k in questions
                }
                a.save(update_fields=["transcript"])
            else:
                marks = {
                    k: values[k] if "points" in pack else sorted(set(values[k]))
                    for k in questions
                }
                a.reviews.create(
                    author=request.user,
                    marks=marks,
                    feedback=values["feedback"],
                    reason=values.get("reason", ""),
                )
            return redirect(detail, pk=pk)
    if current and "points" in pack:
        scores = {k: f"{current.marks[k]} / {v}" for k, v in pack["points"].items()}
    else:
        scores = (
            {
                k: f"{len(current.marks[k])} / {len(v)}"
                for k, v in pack["criteria"].items()
            }
            if current
            else {}
        )
    return render(
        request,
        "detail.html",
        dict(
            a=a,
            pack=pack,
            has_guide=bool(guide),
            parent=parent,
            current=current,
            form=form,
            corrections=[
                (k, prompt, scores[k], a.transcript[k])
                for k, prompt in questions.items()
            ] if current else [],
            scores=scores,
        ),
    )


@never_cache
@login_required
@xframe_options_sameorigin
def lesson_pdf(request, key):
    from .worksheet import printable

    pack = household(request).lessons.get(key)
    if not pack:
        return HttpResponseForbidden()
    from .lesson import ACADEMY
    from django.conf import settings

    if key in ACADEMY:
        content = (settings.BASE_DIR / "lessons" / key / "lesson.pdf").read_bytes()
    else:
        content = printable(pack)
    return HttpResponse(
        content,
        content_type="application/pdf",
        headers={"Content-Disposition": f'inline; filename="{key}.pdf"'},
    )


@never_cache
@login_required
def parent_pdf(request, key):
    guide = guardian_guide(request.user, household(request), key)
    if not guide:
        raise Http404
    response = HttpResponse(
        base64.b64decode(guide["pdf"]), content_type="application/pdf"
    )
    response["Content-Disposition"] = f'inline; filename="{key}-parent-en.pdf"'
    response["X-Robots-Tag"] = "noindex, noarchive"
    return response
