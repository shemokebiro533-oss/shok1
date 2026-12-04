from django.shortcuts import render
from portfolio.models import Project
from reviews.models import Testimonial
from .models import SiteSettings, Partner, Stat, WhyUsItem
from portfolio.models import GalleryImage

def home(request):
    context = {
        "settings_obj": SiteSettings.load(),
        "featured_projects": Project.objects.filter(is_published=True, is_featured=True).prefetch_related("images")[:6],
        "why_us": WhyUsItem.objects.filter(is_active=True),
        "stats": Stat.objects.all(),
        "testimonials": Testimonial.objects.filter(is_active=True)[:6],
        "partners": Partner.objects.filter(is_active=True),
    }
    return render(request, "core/home.html", context)


def about(request):
    context = {
        "settings_obj": SiteSettings.load(),
        "gallery": GalleryImage.objects.filter(is_active=True),
        "partners": Partner.objects.filter(is_active=True),
    }
    return render(request, "core/about.html", context)