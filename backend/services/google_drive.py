from google.oauth2 import service_account
from googleapiclient.discovery import build


import json
import os

SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]

google_credentials = json.loads(
    os.getenv("GOOGLE_CREDENTIALS")
)

credentials = service_account.Credentials.from_service_account_info(
    google_credentials,
    scopes=SCOPES
)
drive_service = build("drive", "v3", credentials=credentials)


def search_files(query):
    results = drive_service.files().list(
        q=query,
        pageSize=10,
        fields="files(id, name, mimeType, modifiedTime, webViewLink)"
    ).execute()

    return results.get("files", [])