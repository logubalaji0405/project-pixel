from django.shortcuts import render


def home(request):
    return render(request, "index.html")

from django.shortcuts import render, redirect
from django.contrib import messages

from .models import (
    SiteSettings,
    HeroSection,
    Technology,
    Service,
    Project,
    AboutSection,
    AboutFeature,
    ProcessStep,
    PricingPlan,
    ContactMessage,
)


def home(request):

    if request.method == "POST":
        ContactMessage.objects.create(
            name=request.POST.get("name", "").strip(),
            email=request.POST.get("email", "").strip(),
            service=request.POST.get("service", "").strip(),
            message=request.POST.get("message", "").strip(),
        )

        messages.success(request, "Your message was submitted successfully!")
        return redirect("home")

    context = {
        "site": SiteSettings.objects.first(),

        "hero": HeroSection.objects.filter(
            is_active=True
        ).first(),

        "technologies": Technology.objects.filter(
            is_active=True
        ).order_by("order"),

        "services": Service.objects.filter(
            is_active=True
        ).order_by("order"),

        "projects": Project.objects.filter(
            is_active=True
        ).order_by("order"),

        "about": AboutSection.objects.filter(
            is_active=True
        ).first(),

        "about_features": AboutFeature.objects.filter(
            is_active=True
        ).order_by("order"),

        "process_steps": ProcessStep.objects.filter(
            is_active=True
        ).order_by("order"),

        "pricing_plans": PricingPlan.objects.filter(
            is_active=True
        ).order_by("order").prefetch_related("features"),
    }

    return render(request, "index.html", context)
