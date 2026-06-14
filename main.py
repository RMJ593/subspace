from ocean import find_similar_companies
from prospeo import find_decision_makers
import csv
from brevo import send_test_email

domain = input("Enter company domain: ")

companies = find_similar_companies(domain)

print("\nCompanies Found:")
print(companies)

all_leads = []

for company in companies:

    print(f"\nSearching contacts for {company}")

    result = find_decision_makers(company)

    if "results" not in result:
        print("No results found")
        continue

    for person_data in result["results"][:5]:

        person = person_data["person"]

        name = person.get("full_name")
        title = person.get("current_job_title")
        linkedin = person.get("linkedin_url")

        print("\n-------------------")
        print("Name:", name)
        print("Title:", title)
        print("LinkedIn:", linkedin)

        all_leads.append({
            "company": company,
            "name": name,
            "title": title,
            "linkedin": linkedin
        })

with open("leads.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["company", "name", "title", "linkedin"]
    )

    writer.writeheader()
    writer.writerows(all_leads)

print("\nSaved to leads.csv")

send_test_email()