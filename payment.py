import os

import requests
from dotenv import load_dotenv

load_dotenv()  # reads the .env file into environment variables

CONSUMER_KEY = os.getenv("MPESA_CONSUMER_KEY")
CONSUMER_SECRET = os.getenv("MPESA_CONSUMER_SECRET")

TOKEN_URL = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"


def get_access_token():
    if not CONSUMER_KEY or not CONSUMER_SECRET:
        raise RuntimeError("Missing MPESA_CONSUMER_KEY or MPESA_CONSUMER_SECRET in .env")

    # requests handles the Basic auth header when you pass auth=(key, secret)
    response = requests.get(TOKEN_URL, auth=(CONSUMER_KEY, CONSUMER_SECRET), timeout=30)
    response.raise_for_status()  # raises an error for 4xx/5xx responses

    return response.json()["access_token"]


if __name__ == "__main__":
    token = get_access_token()
    # Print only the start of the token so the full value doesn't end up in logs
    print("Token received:", token[:10] + "...")