import csv
import json

contacts = []

with open("clean_contacts.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        contact = {
            "fullName": row["name"],
            "companyName": row["company"],
            "emailAddress": row["email"],
            "source": "csv_import",
        }

        contacts.append(contact)

payload = {
    "sourceSystem": "csv_contact_cleaner",
    "recordCount": len(contacts),
    "contacts": contacts,
}

with open("contacts_api_payload.json", "w") as file:
    json.dump(payload, file, indent=2)

print("Saved contacts_api_payload.json")
print(f"Records prepared: {len(contacts)}")
