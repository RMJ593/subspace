import requests

url = "https://api.ocean.io/v3/search/companies/preview"

headers = {
    "X-Api-Token": "api_IYtNJP_uYrmnVwVEVncZJVcJbrQ5M4qtDeaKnWW",
    "Content-Type": "application/json"
}

payload = {
    "size": 10,
    "companiesFilters": {
        "lookalikeDomains": [
            "stripe.com"
        ]
    }
}

response = requests.post(
    url,
    headers=headers,
    json=payload
)

print(response.status_code)
print(response.text)