
from google_auth_oauthlib.flow import InstalledAppFlow
import os

SCOPES = [
    "https://www.googleapis.com/auth/drive.file"
]

flow = InstalledAppFlow.from_client_secrets_file(
    r"C:\Users\Anya\OneDrive\Documents\GitHub\research-copilot\app\credentials\credentials.json",
    SCOPES
)

creds = flow.run_local_server(port=0)

os.makedirs("credentials", exist_ok=True)

with open("credentials/token.json", "w") as token:
    token.write(creds.to_json())

print("Google Drive authorization successful!")
