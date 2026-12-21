from django.contrib.auth.decorators import login_required
from django.http import HttpResponseBadRequest, HttpResponseForbidden
from django.shortcuts import redirect
from django.utils.translation import override
from django.views.decorators.http import require_POST

from .models import Family


def parent_language(get_response):
    def middleware(request):
        language = "de"
        if request.user.is_authenticated and hasattr(request.user, "parent_of"):
            language = request.user.parent_of.menu_language
        with override(language):
            response = get_response(request)
            response.setdefault("Content-Language", language)
            return response

    return middleware


@login_required
@require_POST
def set_language(request):
    if not hasattr(request.user, "parent_of"):
        return HttpResponseForbidden()
    language = request.POST.get("language")
    if language not in ("de", "en"):
        return HttpResponseBadRequest()
    family = request.user.parent_of
    family.menu_language = language
    family.save(update_fields=["menu_language"])
    return redirect("/")
