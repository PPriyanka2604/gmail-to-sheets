# Gmail to Google Sheets Automation

**Name:** Pabbathi Priyanka  
**GitHub:** https://github.com/PPriyanka2604  
**Project Type:** API Integration Automation (Gmail → Google Sheets)

---

## 📖 Project Overview

This project automatically reads unread emails from a Gmail inbox and logs
important details into a Google Sheet using the **Gmail API** and
**Google Sheets API**.

Each time the script runs:
- Unread emails are fetched from Gmail
- Sender, subject, date, and email content are extracted
- Data is appended to a Google Sheet
- Duplicate emails are prevented using a local state manager

This ensures reliable, idempotent email tracking across multiple runs.

---

## ⚙️ Tech Stack

- Python 3
- Gmail API
- Google Sheets API
- OAuth 2.0
- Google API Client Libraries

---

## 📂 Folder Structure
```
gmail-to-sheets/
│
├── src/
│ ├── main.py # Entry point
│ ├── gmail_service.py # Gmail API auth & email fetch
│ ├── email_parser.py # Parses sender, subject, date, content
│ ├── sheets_service.py # Google Sheets read/write logic
│ ├── state_manager.py # Prevents duplicate processing
│ └── logger.py # Logging utility
│
├── proof/ # Proof of execution (screenshots)
│ ├── oauth_consent.png
│ ├── gmail_unread.png
│ └── sheets_data.png
│
├── logs/
│ └── app.log
│
├── state/
│ └── state.json # Stores processed email IDs
│
├── config.py # Configuration values
├── requirements.txt # Python dependencies
├── .gitignore # Excludes secrets & cache
└── README.md
```

## 🔄 Project Flow
```
1. Authentication
   - OAuth 2.0 is used to authenticate Gmail and Google Sheets APIs.

2. Email Fetching
   - `gmail_service.py` fetches unread emails from Gmail.

3. Email Parsing
   - `email_parser.py` extracts:
     - From
     - Subject
     - Date
     - Plain-text content (HTML cleaned)

4. Duplicate Prevention
   - `state_manager.py` stores processed email IDs.
   - Already-processed emails are skipped on subsequent runs.

5. Google Sheets Update
   - `sheets_service.py` appends parsed email data to Google Sheets.

6. Re-run Behavior
   - Running the script again does **not** duplicate old emails.
   - Only new unread emails are processed.


```
## 📸 Proof of Execution

Screenshots are available in the `proof/` folder:

- oauth_consent.png → OAuth consent screen
- gmail_unread.png → Gmail inbox showing unread emails
- sheets_data.png → Google Sheet populated with email data (≥5 rows)

These confirm successful API authentication and data transfer.

## 🎥 Demo Video

A short demo video explaining:
- Project flow
- Gmail → Sheets integration
- Duplicate prevention
- Script re-run behavior
```
🔗 Video Link:  
https://drive.google.com/file/d/1Dij3RCMF8tO0yLKIdk4m8qZLG5hDYGER/view

```

## ▶️ How to Run

```bash
pip install -r requirements.txt
python src/main.py
```
## 🔐 Security Notes

API secrets (credentials.json, token.json) are not committed

Sensitive files are excluded via .gitignore

## ✅ Features Implemented

Gmail API integration

Google Sheets API integration

OAuth 2.0 authentication

Duplicate email prevention

HTML → plain text conversion

Logging with timestamps

## 📌 Future Enhancements

Filter emails by keyword (e.g., Invoice)

Process emails from last 24 hours only

Add email labels column

Docker support

## 🏁 Conclusion

This project demonstrates a clean, reliable Gmail-to-Sheets automation with
proper API handling, state management, and proof of execution.

