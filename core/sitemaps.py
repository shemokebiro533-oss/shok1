from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from portfolio.models import Project

class ShokSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        static = ["core:home", "core:about", "portfolio:list", "bookings:pricing"]
        urls = [reverse(name) for name in static]
        for p in Project.objects.filter(is_published=True):
            urls.append(reverse("portfolio:detail", args=[p.slug]))
        return urls

    def location(self, item):
        return item