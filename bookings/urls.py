from django.urls import path
from . import views

app_name = "bookings"

urlpatterns = [
    path("", views.pricing, name="pricing"),
    path("book/", views.book, name="book"),
]