from .language import set_language
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from . import views

urlpatterns = [
    path("sprache/", set_language),
    path("login/", LoginView.as_view(template_name="login.html")),
    path("logout/", LogoutView.as_view()),
    path("", views.catalogue),
    path("lernen/<slug:key>/", views.home),
    path("lernen/<slug:key>/parent.pdf", views.parent_pdf),
    path("lernen/<slug:key>/lektion.pdf", views.lesson_pdf),
    path("lernen/<slug:key>/blatt/", views.sheet),
    path("bild/<uuid:pk>/", views.scan),
    path("arbeit/<uuid:pk>/", views.detail),
]
