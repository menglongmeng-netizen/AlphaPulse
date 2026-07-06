import requests


class MarketService:

    URL = "https://api.coingecko.com/api/v3/simple/price"

    @staticmethod
    def get_market():

        params = {
            "ids": "bitcoin,ethereum,solana",
            "vs_currencies": "usd",
            "include_24hr_change": "true"
        }

        response = requests.get(MarketService.URL, params=params, timeout=10)

        response.raise_for_status()

        return response.json()