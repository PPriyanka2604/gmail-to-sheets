import os
import base64
from bs4 import BeautifulSoup
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# OAuth scopes (DO NOT CHANGE)
SCOPES = [
    "https://www.googleapis.com/auth/gmail.modify",
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

TOKEN_PATH = "credentials/token.json"
CREDS_PATH = "credentials/credentials.json"


def get_gmail_service():
    """
    Authenticates user and returns Gmail API service
    """
    creds = None

    if os.path.exists(TOKEN_PATH):
        creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)

    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            CREDS_PATH, SCOPES
        )
        creds = flow.run_local_server(port=0)

        with open(TOKEN_PATH, "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def _extract_text_from_part(part):
    """
    Extracts readable text from a Gmail message part
    """
    body = part.get("body", {})
    data = body.get("data")

    if not data:
        return ""

    decoded = base64.urlsafe_b64decode(data).decode(errors="ignore")

    mime_type = part.get("mimeType", "")

    # Plain text email
    if mime_type == "text/plain":
        return decoded.strip()

    # HTML email → clean text
    if mime_type == "text/html":
        soup = BeautifulSoup(decoded, "html.parser")
        return soup.get_text(separator=" ", strip=True)

    return ""


def _get_email_body(payload):
    """
    Handles multipart emails safely
    """
    # Multipart email
    if "parts" in payload:
        for part in payload["parts"]:
            text = _extract_text_from_part(part)
            if text:
                return text

    # Single part email
    return _extract_text_from_part(payload)


def fetch_unread_emails(service, max_results=10):
    """
    Fetches unread Gmail messages and returns clean data
    """
    results = service.users().messages().list(
        userId="me",
        labelIds=["UNREAD"],
        maxResults=max_results
    ).execute()

    messages = results.get("messages", [])
    emails = []

    for msg in messages:
        msg_data = service.users().messages().get(
            userId="me",
            id=msg["id"],
            format="full"
        ).execute()

        headers = msg_data["payload"].get("headers", [])
        payload = msg_data["payload"]

        sender = subject = date = ""

        for h in headers:
            if h["name"] == "From":
                sender = h["value"]
            elif h["name"] == "Subject":
                subject = h["value"]
            elif h["name"] == "Date":
                date = h["value"]

        body_text = _get_email_body(payload)

        emails.append([
            sender,
            subject,
            date,
            body_text[:500]  # limit size for Sheets
        ])

    return emails
