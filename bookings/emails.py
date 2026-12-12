import logging

from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string

logger = logging.getLogger(__name__)


def send_booking_emails(booking):
    # Notify website owner
    try:
        context = {
            "booking": booking,
            "admin_url": (
                f"{settings.SITE_URL}/admin/bookings/booking/"
                f"{booking.pk}/change/"
            ),
        }

        subject = f"New SHOK Booking: {booking.name}"

        text_content = render_to_string(
            "emails/booking_owner.txt", context
        )
        html_content = render_to_string(
            "emails/booking_owner.html", context
        )

        email = EmailMultiAlternatives(
            subject,
            text_content,
            settings.DEFAULT_FROM_EMAIL,
            [settings.OWNER_EMAIL],
        )

        email.attach_alternative(html_content, "text/html")
        email.send(fail_silently=False)

        logger.info("Owner notification sent for booking %s", booking.pk)

    except Exception:
        logger.exception("Owner notification failed for booking %s", booking.pk)

    # Confirm booking to customer
    try:
        context = {"booking": booking}

        email = EmailMultiAlternatives(
            "Thank you for booking with SHOK",
            render_to_string("emails/booking_client.txt", context),
            settings.DEFAULT_FROM_EMAIL,
            [booking.email],
        )

        email.attach_alternative(
            render_to_string("emails/booking_client.html", context),
            "text/html",
        )

        email.send(fail_silently=False)

        logger.info("Customer confirmation sent for booking %s", booking.pk)

    except Exception:
        logger.exception("Customer confirmation failed for booking %s", booking.pk)