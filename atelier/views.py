from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Q
from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.cache import never_cache
from .models import Family, Attempt
from .forms import Upload, Transcript, Marking
from .lesson import QUESTIONS, PASSAGE, CRITERIA


def household(request):
    return get_object_or_404(Family, Q(guardian=request.user) | Q(learner=request.user))


@never_cache
@login_required
@transaction.atomic
def home(request):
    family = household(request)
    parent = request.user == family.guardian
    history = family.attempt_set.defer("scan").order_by("-number")
    last = history.first()
    ready = family.assigned and (not last or last.reviews.exists())
    number = last.number + 1 if last else 1
    upload = Upload(initial={"number": number})
    if request.method == "POST":
        if parent and not family.assigned:
            family.assigned = True
            family.save()
            return redirect("/")
        if parent or not ready:
            return HttpResponseForbidden()
        upload = Upload(request.POST, request.FILES)
        if upload.is_valid():
            if number != upload.cleaned_data["number"]:
                return HttpResponse(status=409)
            a, _ = Attempt.objects.get_or_create(
                family=family,
                number=number,
                defaults={"scan": upload.cleaned_data["scan"]},
            )
            return redirect(detail, pk=a.pk)
    return render(
        request,
        "home.html",
        dict(
            parent=parent,
            family=family,
            history=history,
            ready=ready,
            upload=upload,
            last=last,
        ),
    )


@never_cache
@login_required
def sheet(request):
    if not household(request).assigned:
        return HttpResponseForbidden()
    return render(request, "sheet.html", dict(passage=PASSAGE, questions=QUESTIONS))


@never_cache
@login_required
def scan(request, pk):
    a = get_object_or_404(Attempt, pk=pk, family=household(request))
    return HttpResponse(bytes(a.scan), content_type="image/jpeg")


@never_cache
@login_required
@transaction.atomic
def detail(request, pk):
    family = household(request)
    parent = family.guardian == request.user
    a = get_object_or_404(
        Attempt.objects.select_for_update().defer("scan"), family=family, pk=pk
    )
    current = a.reviews.first()
    data = request.POST if request.method == "POST" else None
    form = None
    if parent:
        if not a.transcript:
            form = Transcript(data)
        else:
            initial = {**current.marks, "feedback": current.feedback} if current else {}
            form = Marking(data, override=bool(current), initial=initial)
    if data is not None:
        if not parent:
            return HttpResponseForbidden()
        if data.get("stage") != ("mark" if a.transcript else "confirm"):
            return HttpResponse(status=409)
        if form.is_valid():
            values = form.cleaned_data
            if not a.transcript:
                a.transcript = {k: values[k] for k in QUESTIONS}
                a.save(update_fields=["transcript"])
            else:
                marks = {k: sorted(set(values[k])) for k in QUESTIONS}
                a.reviews.create(
                    author=request.user,
                    marks=marks,
                    feedback=values["feedback"],
                    reason=values.get("reason", ""),
                )
            return redirect(detail, pk=pk)
    scores = (
        {k: f"{len(current.marks[k])} / {len(v)}" for k, v in CRITERIA.items()}
        if current
        else {}
    )
    return render(
        request,
        "detail.html",
        dict(a=a, parent=parent, current=current, form=form, scores=scores),
    )
