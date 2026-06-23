import csv

def clean_contact(row):
    return {
        "name": row["first_name"].strip().title() + " " + row["last_name"].strip().title(),
        "company": row["company"].strip().title(),
        "email": row["email"].strip().lower(),
    }

clean_contacts = []
total_rows = 0
skipped_rows = 0

with open("messy_contacts.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total_rows = total_rows + 1
        if "@" not in row["email"]:
            print(f"Skipping invalid email: {row['email']}")
            skipped_rows = skipped_rows + 1
            continue

        contact = clean_contact(row)
        clean_contacts.append(contact)

with open("clean_contacts.csv", "w", newline="") as file:
    fieldnames = ["name", "company", "email"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    for contact in clean_contacts:
        writer.writerow(contact)

for contact in clean_contacts:
    print(f"{contact['name']} | {contact['company']} | {contact['email']}")

print("Saved clean_contacts.csv")
print(f"Total rows: {total_rows}")
print(f"Clean contacts: {len(clean_contacts)}")
print(f"Skipped rows: {skipped_rows}")