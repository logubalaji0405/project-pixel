import json
import os

import firebase_admin
from firebase_admin import credentials, firestore


def get_firestore_client():
    """Return a Firestore client using the FIREBASE_SERVICE_ACCOUNT env var."""
    try:
        app = firebase_admin.get_app()
    except ValueError:
        service_account_json = os.environ.get("FIREBASE_SERVICE_ACCOUNT")

        if not service_account_json:
            raise RuntimeError(
                "FIREBASE_SERVICE_ACCOUNT environment variable is not configured."
            )

        try:
            service_account_data = json.loads(service_account_json)
        except json.JSONDecodeError as exc:
            raise RuntimeError(
                "FIREBASE_SERVICE_ACCOUNT is not valid JSON."
            ) from exc

        credential = credentials.Certificate(service_account_data)
        app = firebase_admin.initialize_app(credential)

    return firestore.client(app=app)
