from django.db import models
from django.utils.text import slugify

class SiteSettings(models.Model):
    """Singleton model for site-wide settings."""
    site_name = models.CharField(max_length=100, default="Shok")
    tagline = models.CharField(max_length=200, blank=True)
    owner_email = models.EmailField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    address = models.CharField(max_length=255, blank=True)
    instagram_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    hero_heading = models.CharField(max_length=200, blank=True)
    hero_text = models.TextField(blank=True)
    hero_image = models.ImageField(upload_to="hero/", blank=True, null=True,
                                   help_text="Background image for the homepage hero section.")
    why_us_text = models.TextField(blank=True)

    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return self.site_name

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Partner(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to="partners/")
    website_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class Stat(models.Model):
    ICON_CHOICES = [
        ("briefcase", "Briefcase"),
        ("users", "Users"),
        ("award", "Award"),
        ("star", "Star"),
        ("check-circle", "Check Circle"),
        ("trending-up", "Trending Up"),
    ]
    label = models.CharField(max_length=100)
    value = models.PositiveIntegerField()
    suffix = models.CharField(max_length=10, blank=True, default="+")
    icon = models.CharField(max_length=30, choices=ICON_CHOICES, default="briefcase")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.label}: {self.value}"


class WhyUsItem(models.Model):
    ICON_CHOICES = [
        ("check-circle", "Check"),
        ("zap", "Zap"),
        ("shield", "Shield"),
        ("heart", "Heart"),
        ("star", "Star"),
        ("award", "Award"),
    ]
    title = models.CharField(max_length=100)
    text = models.TextField()
    icon = models.CharField(max_length=30, choices=ICON_CHOICES, default="check-circle")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title