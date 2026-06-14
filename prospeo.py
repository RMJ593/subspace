print("NEW PROSPEO FILE LOADED")
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("PROSPEO_API_KEY")

def find_decision_makers(domain):

    url = "https://api.prospeo.io/search-person"

    headers = {
        "X-KEY": API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "page": 1,
        "filters": {
            "company": {
                "websites": {
                    "include": [domain]
                }
            }
        }
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    print("Status Code:", response.status_code)

    try:
        return response.json()
    except:
        return response.text