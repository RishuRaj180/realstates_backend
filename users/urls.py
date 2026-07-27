from django.urls import path
from .views import (
    register,
    login,
    profile,
    update_profile,
    change_password,
    get_properties,
    get_property,
)

urlpatterns = [
    path("register/", register),
    path("login/", login),
    path("profile/", profile),
    path("properties/", get_properties),
    path("properties/<int:id>/", get_property),
    path("update-profile/", update_profile),
    path("change-password/", change_password),
]