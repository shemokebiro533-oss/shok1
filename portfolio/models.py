from django.db import models
from django.urls import reverse
from django.utils.text import slugify

class PortfolioProfile(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=150, blank=True)
    photo = models.ImageField(upload_to="profile/", blank=True)
    bio = models.TextField(blank=True)
    skills = models.TextField(help_text="Comma-separated list", blank=True)
    experience = models.TextField(blank=True)

    def __str__(self):
        return self.name

    # ADD THIS METHOD:
    def get_skills_list(self):
        if self.skills:
            return [s.strip() for s in self.skills.split(",") if s.strip()]
        return []

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1, defaults={"name": "Shok"})
        return obj


class Project(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    category = models.CharField(max_length=100)
    short_description = models.TextField(blank=True)
    full_description = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to="projects/covers/", blank=True)
    completion_date = models.DateField(blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "-completion_date"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)[:50]
            if Project.objects.filter(slug=self.slug).exists():
                import uuid
                self.slug = f"{self.slug}-{uuid.uuid4().hex[:6]}"
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("portfolio:detail", args=[self.slug])

    def __str__(self):
        return self.title


class ProjectImage(models.Model):
    project = models.ForeignKey(Project, related_name="images", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="projects/gallery/")
    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.project.title} - {self.id}"


class GalleryImage(models.Model):
    image = models.ImageField(upload_to="gallery/")
    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.caption or f"Gallery {self.id}"