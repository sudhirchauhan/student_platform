from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from . import views

urlpatterns = [
    path("login/", LoginView.as_view(template_name="login.html")),
    path("logout/", LogoutView.as_view()),
    path("", views.home),
    path("blatt/", views.sheet),
    path("bild/<uuid:pk>/", views.scan),
    path("arbeit/<uuid:pk>/", views.detail),
]
