from django.shortcuts import render
from .models import Testimonial

def review_list(request):
    return render(request, "reviews/list.html", {"testimonials": Testimonial.objects.filter(is_active=True)})