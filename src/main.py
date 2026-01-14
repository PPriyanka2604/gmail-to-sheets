from gmail_service import get_gmail_service, fetch_unread_emails
from sheets_service import get_sheets_service, create_sheet, append_row


def main():
    gmail_service = get_gmail_service()
    sheets_service = get_sheets_service()

    # Create sheet via API (NO 404 EVER)
    sheet_id = create_sheet(sheets_service)
    print("✅ Created Google Sheet:", sheet_id)

    emails = fetch_unread_emails(gmail_service, max_results=10)
    print(f"📬 Found {len(emails)} unread emails. Uploading to Google Sheets...")

    # Header row
    append_row(sheets_service, sheet_id, ["From", "Subject", "Date", "Content"])

    for email in emails:
        append_row(sheets_service, sheet_id, email)

    print("🎉 Emails successfully added to Google Sheets!")


if __name__ == "__main__":
    main()
