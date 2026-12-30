
import logging
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import render, redirect
from django.contrib import messages

from firebase_admin import firestore

from .firebase_config import get_firestore_client

logger = logging.getLogger(__name__)


def home(request):

    # Handle form submissions
    if request.method == "POST":

        form_type = request.POST.get("form_type")

        try:
            db = get_firestore_client()

            # FEEDBACK FORM
            if form_type == "feedback":

                name = request.POST.get("name", "").strip()
                rating = request.POST.get("rating", "")
                message = request.POST.get("message", "").strip()

                try:
                    rating = int(rating)
                except (ValueError, TypeError):
                    rating = 0

                if not name or not message or not 1 <= rating <= 5:
                    messages.error(request, "Please enter valid feedback.")
                    return redirect("/#feedback")

                db.collection("feedback").add({
                    "name": name,
                    "rating": rating,
                    "message": message,
                    "createdAt": firestore.SERVER_TIMESTAMP,
                })

                messages.success(
                    request,
                    "Thank you for your feedback!"
                )

                return redirect("/#feedback")

            # CONTACT FORM
            elif form_type == "contact":

                name = request.POST.get("name", "").strip()
                email = request.POST.get("email", "").strip()
                phone = request.POST.get("phone", "").strip()
                service = request.POST.get("service", "").strip()
                message = request.POST.get("message", "").strip()

                if not name or not email or not service or not message:
                    messages.error(request, "Please fill all required fields.")
                    return redirect("/#contact")

                db.collection("contacts").add({
                    "name": name,
                    "email": email,
                    "phone": phone,
                    "service": service,
                    "message": message,
                    "createdAt": firestore.SERVER_TIMESTAMP,
                })
                send_mail(
    subject=f"New Project Pixel Enquiry - {service}",
    message=f"""
New customer enquiry received!

Name: {name}
Email: {email}
Phone: {phone}
Service: {service}

Message:
{message}
""",
    from_email=settings.DEFAULT_FROM_EMAIL,
    recipient_list=[settings.CONTACT_NOTIFICATION_EMAIL],
    fail_silently=True,
)
                messages.success(
                    request,
                    "Your message was submitted successfully!"
                )

                return redirect("/#contact")

        except Exception:
            logger.exception("Firebase form submission failed")
            messages.error(
                request,
                "Unable to submit right now. Please try again later."
            )

            return redirect("/#feedback" if form_type == "feedback" else "/#contact")

    # GET: Display feedback
    feedbacks = []

    try:
        db = get_firestore_client()

        documents = (
            db.collection("feedback")
            .order_by("createdAt", direction=firestore.Query.DESCENDING)
            .limit(30)
            .stream()
        )

        for document in documents:
            data = document.to_dict()

            feedbacks.append({
                "name": data.get("name", ""),
                "rating": data.get("rating", 0),
                "message": data.get("message", ""),
                "created_at": data.get("createdAt"),
            })

    except Exception:
        logger.exception("Unable to load Firebase feedback")

    return render(request, "index.html", {
        "feedbacks": feedbacks
    })
