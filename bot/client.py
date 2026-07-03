import os
import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://demo-fapi.binance.com"


class BinanceClient:

    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.secret_key = os.getenv("BINANCE_SECRET_KEY")

    def get_server_time(self):
        r = requests.get(BASE_URL + "/fapi/v1/time")
        return r.json()["serverTime"]

    def post(self, endpoint, params):

        params["timestamp"] = self.get_server_time()

        query = urlencode(params)

        signature = hmac.new(
            self.secret_key.encode(),
            query.encode(),
            hashlib.sha256,
        ).hexdigest()

        params["signature"] = signature

        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        response = requests.post(
            BASE_URL + endpoint,
            headers=headers,
            params=params,
        )

        return response.json()


def get_client():
    return BinanceClient()