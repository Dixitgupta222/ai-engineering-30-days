
import os
import requests
from dotenv import load_dotenv

load_dotenv()

url = "http://127.0.0.1:8000/webhooks/new-lead"

headers = {
    "X-Webhook-Secret": os.getenv("WEBHOOK_SECRET")
}

payload = {
    "name": "Python Webhook Lead",
    "company": "Tech Solutions",
    "message": "We want to automate our customer support using AI.",
    "company_size": 100
}

response = requests.post(
    url,
    json=payload,
    headers=headers
)

print("Status:", response.status_code)
print("Response:", response.json())
