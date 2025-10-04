from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from home import views

urlpatterns = [
    path("", views.index, name="index"),
    path("contact/", views.contact, name="contact"),
    path("login/", views.login, name="login"),
    path("register/", views.register, name="register"),
    path("profile/", views.profile, name="profile"),
    path("logout/", views.logout_view, name="logout"),
    path("appointment/", views.appointment, name="appointment"),
    path("about/", views.about, name="about"),
    path(
        "delete_appointment/<int:id>/",
        views.delete_appointment,
        name="delete_appointment",
    ),
    path(
        "update_appointment/<int:id>/",
        views.update_appointment,
        name="update_appointment",
    ),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
