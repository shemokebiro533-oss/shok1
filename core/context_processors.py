from .models import SiteSettings, Partner

def site_settings(request):
    return {
        "site": SiteSettings.load(),
        "nav_partners": Partner.objects.filter(is_active=True)[:20],
    }