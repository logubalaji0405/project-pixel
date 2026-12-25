
from django.db import models


class SiteSettings(models.Model):
    site_name = models.CharField(max_length=100, default="ProjectPixel")
    logo_text = models.CharField(max_length=20, default="P")
    email = models.EmailField(blank=True)
    instagram = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    footer_description = models.TextField(blank=True)

    def __str__(self):
        return self.site_name


class HeroSection(models.Model):
    label = models.CharField(max_length=100, default="CREATIVE DIGITAL STUDIO")
    heading = models.CharField(max_length=200)
    highlighted_text = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    button_text = models.CharField(max_length=50, default="Start a Project")
    button_link = models.CharField(max_length=200, default="#contact")
    second_button_text = models.CharField(max_length=50, default="Explore Our Work")
    second_button_link = models.CharField(max_length=200, default="#work")
    projects_count = models.CharField(max_length=20, default="03+")
    technologies_count = models.CharField(max_length=20, default="05+")
    commitment = models.CharField(max_length=20, default="100%")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.heading


class Technology(models.Model):
    name = models.CharField(max_length=50)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.name


class Service(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    icon = models.CharField(
        max_length=100,
        default="bi-code-square",
        help_text="Bootstrap Icon class, e.g. bi-code-square"
    )
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class Project(models.Model):
    title = models.CharField(max_length=150)
    category = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to="projects/")
    technologies = models.CharField(
        max_length=300,
        help_text="Separate technologies with commas"
    )
    project_url = models.URLField(blank=True)
    button_text = models.CharField(max_length=50, default="View Live Project")
    is_in_development = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class AboutSection(models.Model):
    label = models.CharField(max_length=100, default="ABOUT PROJECTPIXEL")
    heading = models.CharField(max_length=200)
    highlighted_text = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    button_text = models.CharField(max_length=100, default="Let's Work Together")
    button_link = models.CharField(max_length=200, default="#contact")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.heading


class AboutFeature(models.Model):
    title = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class ProcessStep(models.Model):
    number = models.CharField(max_length=10, default="01")
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=100, default="bi-code-slash")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class PricingPlan(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    icon = models.CharField(max_length=100, default="bi-window-stack")
    button_text = models.CharField(max_length=100, default="Discuss Your Project")
    button_link = models.CharField(max_length=200, default="#contact")
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class PricingFeature(models.Model):
    plan = models.ForeignKey(
        PricingPlan,
        on_delete=models.CASCADE,
        related_name="features"
    )
    title = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    service = models.CharField(max_length=150)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.service}"
