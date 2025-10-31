import requests

class BinanceAPI:
    def __init__(self):
        self.base_url = "https://api.binance.com/api/v3"

    def get_coin_price(self, coin_id: str, currency: str) -> float:
        symbol = f"{coin_id.upper()}{currency.upper()}T"

        url = f"{self.base_url}/ticker/price"
        params = {"symbol": symbol}

        response = requests.get(url, params=params)
        data = response.json()

        if 'code' in data:  # Error response
            raise Exception(f"Binance API error: {data['msg']}")

        return float(data['price'])



