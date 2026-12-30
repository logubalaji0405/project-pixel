import logging

from django.contrib import messages
from django.shortcuts import redirect, render
from firebase_admin import firestore

from .firebase_config import get_firestore_client

logger = logging.getLogger(__name__)


def home(request):
    # ---------------------------------
    # POST: Feedback submission
    # ---------------------------------
    if request.method == "POST":
        form_type = request.POST.get("form_type", "").strip()

        if form_type == "feedback":
            name = request.POST.get("name", "").strip()
            rating_value = request.POST.get("rating", "").strip()
            feedback_message = request.POST.get("message", "").strip()

            try:
                rating = int(rating_value)
            except (TypeError, ValueError):
                rating = 0

            if not name or not feedback_message or rating not in range(1, 6):
                messages.error(request, "Please enter valid feedback.")
                return redirect("/#feedback")

            try:
                db = get_firestore_client()
                doc_ref = db.collection("feedback").add({
                    "name": name,
                    "rating": rating,
                    "message": feedback_message,
                    "createdAt": firestore.SERVER_TIMESTAMP,
                })
                logger.info("Feedback saved to Firestore: %s", doc_ref[1].id)
                messages.success(request, "Thank you for your feedback!")
            except Exception:
                logger.exception("Firebase feedback save failed")
                messages.error(
                    request,
                    "Unable to submit feedback. Please try again later.",
                )

            return redirect("/#feedback")

        # Contact form is submitted through the WhatsApp JavaScript in index.html.
        # Do not save contact submissions to Firestore.
        if form_type == "contact":
            return redirect("/#contact")

    # ---------------------------------
    # GET: Load feedback from Firestore
    # ---------------------------------
    feedbacks = []

    try:
        db = get_firestore_client()
        documents = db.collection("feedback").stream()

        for document in documents:
            data = document.to_dict() or {}
            created_at = data.get("createdAt")

            feedbacks.append({
                "id": document.id,
                "name": data.get("name", ""),
                "rating": data.get("rating", 0),
                "message": data.get("message", ""),
                "created_at": created_at,
            })

        # Sort newest first. Documents without createdAt go to the bottom.
        def timestamp_value(item):
            value = item.get("created_at")
            if value is None:
                return 0
            if hasattr(value, "timestamp"):
                return value.timestamp()
            return 0

        feedbacks.sort(key=timestamp_value, reverse=True)
        feedbacks = feedbacks[:30]
        logger.info("Loaded %s feedback document(s) from Firestore", len(feedbacks))

    except Exception:
        logger.exception("Unable to load Firebase feedback")

    return render(request, "index.html", {"feedbacks": feedbacks})
