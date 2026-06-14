import requests
import os
from dotenv import load_dotenv

load_dotenv()

headers = {
    "api-key": os.getenv("BREVO_API_KEY")
}

response = requests.get(
    "https://api.brevo.com/v3/account",
    headers=headers
)

print(response.status_code)
print(response.text)