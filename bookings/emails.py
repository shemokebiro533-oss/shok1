import logging
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from django.urls import reverse

logger = logging.getLogger(__name__)


def send_booking_emails(booking):
    try:
        # Owner notification
        subject_owner = f"New booking: {booking.name} — {booking.service}"
        ctx = {
            "booking": booking,
            "admin_url": f"{settings.SITE_URL if hasattr(settings, 'SITE_URL') else ''}"
                        f"/admin/bookings/booking/{booking.pk}/change/",
        }
        html_owner = render_to_string("emails/booking_owner.html", ctx)
        text_owner = render_to_string("emails/booking_owner.txt", ctx)
        msg = EmailMultiAlternatives(subject_owner, text_owner, settings.DEFAULT_FROM_EMAIL, [settings.OWNER_EMAIL])
        msg.attach_alternative(html_owner, "text/html")
        msg.send()

        # Client thank-you
        subject_client = "Thank you for booking with Shok"
        html_client = render_to_string("emails/booking_client.html", {"booking": booking})
        text_client = render_to_string("emails/booking_client.txt", {"booking": booking})
        msg = EmailMultiAlternatives(subject_client, text_client, settings.DEFAULT_FROM_EMAIL, [booking.email])
        msg.attach_alternative(html_client, "text/html")
        msg.send()
    except Exception:
        logger.exception("Failed to send booking emails for booking %s", booking.pk)