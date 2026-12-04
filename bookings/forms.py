from django import forms
from django.utils import timezone
from .models import Booking, Service

class BookingForm(forms.ModelForm):
    # Honeypot field — bots fill it, humans don't see it
    website = forms.CharField(required=False, widget=forms.HiddenInput)

    class Meta:
        model = Booking
        fields = ["name", "email", "phone", "service", "preferred_date", "preferred_time", "message"]
        widgets = {
            "preferred_date": forms.DateInput(attrs={"type": "date"}),
            "preferred_time": forms.TimeInput(attrs={"type": "time"}),
            "message": forms.Textarea(attrs={"rows": 4}),
        }

    def clean_preferred_date(self):
        d = self.cleaned_data["preferred_date"]
        if d < timezone.localdate():
            raise forms.ValidationError("Please choose a future date.")
        return d

    def clean_website(self):
        # Honeypot — must be empty
        if self.cleaned_data.get("website"):
            raise forms.ValidationError("Spam detected.")
        return ""
