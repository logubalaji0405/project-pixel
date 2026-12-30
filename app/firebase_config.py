
import os
import json
import firebase_admin
from firebase_admin import credentials, firestore


def get_firestore_client():
    try:
        app = firebase_admin.get_app()
    except ValueError:
        service_account = os.environ.get("FIREBASE_SERVICE_ACCOUNT")

        if not service_account:
            raise RuntimeError("Firebase credentials are not configured.")

        credentials_data = json.loads(service_account)
        cred = credentials.Certificate(credentials_data)

        app = firebase_admin.initialize_app(cred)

    return firestore.client(app=app)
