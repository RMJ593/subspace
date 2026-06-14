import requests
import os
from dotenv import load_dotenv

load_dotenv()

def send_test_email():

    url = "https://api.brevo.com/v3/smtp/email"

    headers = {
        "accept": "application/json",
        "api-key": os.getenv("BREVO_API_KEY"),
        "content-type": "application/json"
    }

    payload = {
        "sender": {
            "name": "CheckMyCourse",
            "email": "riyamary593@gmail.com"
        },
        "to": [
            {
                "email": "riyamary593@gmail.com",
                "name": "Riya"
            }
        ],
        "subject": "Lead Generation Project Test",
        "htmlContent": """
        <html>
        <body>
            <h2>Hello Riya!</h2>
            <p>Your lead generation project is working.</p>
        </body>
        </html>
        """
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    print("Email Status:", response.status_code)
    print(response.text)