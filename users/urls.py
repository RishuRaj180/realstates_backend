from django.urls import path
from .views import register, login, get_properties

urlpatterns = [
    path("register/", register),
    path("login/", login),
    path("properties/", get_properties),
]