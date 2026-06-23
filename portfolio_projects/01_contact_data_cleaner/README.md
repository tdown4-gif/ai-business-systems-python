# Contact Data Cleaner and API Payload Transformer

## Business Problem
Business teams often export contact lists from spreadsheets or CRMs with inconsistent formatting, extra spaces, mixed capitalization, and invalid email addresses. Before that data can be imported into another system, it needs to be cleaned, validated, and reshaped into a format an API can use.

## Plain-English Manager Explanation
This project takes a messy contact spreadsheet, cleans the contact records, skips obviously invalid emails, creates a clean CSV file, and converts the cleaned records into a JSON payload that could be sent to a CRM, marketing platform, or other business system API.

## Workflow
```text
messy_contacts.csv
    -> clean_csv_contacts.py
    -> clean_contacts.csv
    -> csv_to_api_payload.py
    -> contacts_api_payload.json
```

## What It Does
- Reads messy contact records from `messy_contacts.csv`
- Cleans names, company names, and email addresses
- Skips rows with invalid email addresses
- Writes valid records to `clean_contacts.csv`
- Converts clean CSV rows into an API-style JSON payload
- Prints row counts so a business user can see what happened

## Requirements
- Python 3
- No external Python packages required
- Input CSV named `messy_contacts.csv`
- Input columns:
  - `first_name`
  - `last_name`
  - `company`
  - `email`

## How To Run
From this project folder:

```bash
python3 clean_csv_contacts.py
python3 csv_to_api_payload.py
```

## Example Input
```csv
first_name,last_name,company,email
  maya ,CHEN,northstar analytics, MAYA.CHEN@EXAMPLE.COM
luis, rivera ,brightpath health,Luis.Rivera@Example.com
Jordan,Lee,Acme Corp,jordan.lee.example.com
```

## Example Clean CSV Output
```csv
name,company,email
Maya Chen,Northstar Analytics,maya.chen@example.com
Luis Rivera,Brightpath Health,luis.rivera@example.com
```

## Example API Payload Output Excerpt
```json
{
  "sourceSystem": "csv_contact_cleaner",
  "recordCount": 3,
  "contacts": [
    {
      "fullName": "Maya Chen",
      "companyName": "Northstar Analytics",
      "emailAddress": "maya.chen@example.com",
      "source": "csv_import"
    }
  ]
}
```

## User Stories
- As an operations analyst, I want to clean exported contact data so it can be imported into another system.
- As a sales manager, I want invalid email records skipped so bad data does not enter the CRM.
- As a solutions analyst, I want clean records converted to JSON so they are closer to an API-ready format.
- As a business user, I want a processing summary so I can trust the output.

## Acceptance Criteria
- The script reads all rows from `messy_contacts.csv`
- Names and company names are title-cased
- Email addresses are lowercased
- Rows without `@` in the email field are skipped
- Clean records are written to `clean_contacts.csv`
- Clean records are transformed into `contacts_api_payload.json`
- The terminal shows total rows, clean contacts, skipped rows, and records prepared

## Test Cases
1. A valid contact with extra spaces should be stripped and formatted correctly.
2. A mixed-case company name should be converted to title case.
3. An uppercase email should be converted to lowercase.
4. A row with no `@` in the email should be skipped.
5. The clean contact count should match the number of valid input rows.
6. The JSON payload `recordCount` should match the number of contacts in the payload.

## Edge Cases
- Missing expected columns
- Blank required fields
- Duplicate email addresses
- Emails with unusual but valid formats
- Very large CSV files
- Contacts that already exist in a destination CRM

## Privacy And Security Notes
- Use sample or anonymized data for demos and portfolio work.
- Do not commit real customer contact lists to GitHub.
- Treat email addresses and names as personal data.
- Validate and review data before sending it to any external API.
- Store API keys in environment variables, never directly in code.

## Limitations
- Email validation only checks whether `@` exists.
- The script expects fixed column names.
- Duplicate contacts are not detected yet.
- Invalid rows are skipped but not written to a separate review file.
- The JSON payload is created locally and is not sent to a real API yet.

## Next Improvements
- Add a rejected-records CSV for skipped rows.
- Add duplicate detection by email address.
- Add stronger email validation.
- Add command-line input and output file options.
- Add automated tests.
- Connect the JSON payload to a mock or real API endpoint.
