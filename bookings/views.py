from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import transaction
from django.views.decorators.http import require_http_methods
from .models import Service
from .forms import BookingForm
from .emails import send_booking_emails


def pricing(request):
    services = Service.objects.filter(is_active=True)
    form = BookingForm()
    return render(request, "bookings/pricing.html", {"services": services, "form": form})


@require_http_methods(["POST"])
def book(request):
    form = BookingForm(request.POST)
    if form.is_valid():
        booking = form.save()
        transaction.on_commit(lambda: send_booking_emails(booking))
        messages.success(request, "Thank you! Your booking request has been received. We'll be in touch shortly.")
        return redirect("bookings:pricing")
    services = Service.objects.filter(is_active=True)
    messages.error(request, "Please correct the errors below.")
    return render(request, "bookings/pricing.html", {"services": services, "form": form})