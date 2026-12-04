from django.contrib import admin
from django.utils.html import format_html
from .models import PortfolioProfile, Project, ProjectImage, GalleryImage


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1


@admin.register(PortfolioProfile)
class PortfolioProfileAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not PortfolioProfile.objects.exists()


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "is_featured", "is_published", "order", "cover_preview")
    list_filter = ("is_featured", "is_published", "category")
    search_fields = ("title", "category")
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ("is_featured", "is_published", "order")
    inlines = [ProjectImageInline]

    @admin.display(description="Cover")
    def cover_preview(self, obj):
        if obj.cover_image:
            return format_html('<img src="{}" style="height:48px;border-radius:4px" />', obj.cover_image.url)
        return "—"


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ("__str__", "order", "is_active", "thumb")
    list_editable = ("order", "is_active")

    @admin.display(description="Preview")
    def thumb(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:60px;border-radius:4px" />', obj.image.url)
        return "—"