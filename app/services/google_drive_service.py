
import os
import io

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseUpload, MediaIoBaseDownload


BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

CREDENTIALS_FILE = os.path.join(
    BASE_DIR, "credentials", "credentials.json"
)

TOKEN_FILE = os.path.join(
    BASE_DIR, "credentials", "token.json"
)

SCOPES = [
    "https://www.googleapis.com/auth/drive.file"
]


def get_drive_service():

    creds = None

    # 1. Check whether we already have an access token
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(
            TOKEN_FILE,
            SCOPES
        )

    # 2. Refresh expired credentials if possible
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())

    # 3. If we don't have valid credentials, authorize once
    if not creds or not creds.valid:

        flow = InstalledAppFlow.from_client_secrets_file(
            CREDENTIALS_FILE,
            SCOPES
        )

        creds = flow.run_local_server(port=0)

        # Save credentials for future requests
        os.makedirs(os.path.dirname(TOKEN_FILE), exist_ok=True)

        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    # 4. Build Google Drive API service
    service = build(
        "drive",
        "v3",
        credentials=creds
    )

    return service
