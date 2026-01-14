from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
import os

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

TOKEN_PATH = "credentials/token.json"


def get_sheets_service():
    creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)
    return build("sheets", "v4", credentials=creds)


def create_sheet(service, title="Gmail Email Logs"):
    spreadsheet = {
        "properties": {"title": title},
        "sheets": [{
            "properties": {"title": "Sheet1"}
        }]
    }
    result = service.spreadsheets().create(
        body=spreadsheet
    ).execute()
    return result["spreadsheetId"]


def append_row(service, spreadsheet_id, row):
    service.spreadsheets().values().append(
        spreadsheetId=spreadsheet_id,
        range="Sheet1!A:D",
        valueInputOption="RAW",
        insertDataOption="INSERT_ROWS",
        body={"values": [row]}
    ).execute()
