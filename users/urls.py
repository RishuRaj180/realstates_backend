from django.urls import path
from .views import (
    register,
    login,
    profile,
    update_profile,
    change_password,
    book_visit,
    my_bookings,
    cancel_booking,
    get_properties,
    get_property,
)

urlpatterns = [
    path("register/", register),
    path("login/", login),
    path("profile/", profile),
    path("properties/", get_properties),
    path("properties/<int:id>/", get_property),
    path("book-visit/", book_visit),
    path("update-profile/", update_profile),
    path("change-password/", change_password),
    path("my-bookings/", my_bookings),
    path("cancel-booking/", cancel_booking),
]