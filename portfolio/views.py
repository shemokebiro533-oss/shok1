from django.shortcuts import render, get_object_or_404
from .models import Project, PortfolioProfile

def portfolio_list(request):
    category = request.GET.get("category", "")
    projects = Project.objects.filter(is_published=True)
    if category:
        projects = projects.filter(category=category)
    categories = Project.objects.filter(is_published=True).values_list("category", flat=True).distinct()
    return render(request, "portfolio/list.html", {
        "profile": PortfolioProfile.load(),
        "projects": projects,
        "categories": categories,
        "active_category": category,
    })


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug, is_published=True)
    related = Project.objects.filter(is_published=True).exclude(pk=project.pk)[:3]
    return render(request, "portfolio/detail.html", {
        "project": project,
        "related": related,
    })