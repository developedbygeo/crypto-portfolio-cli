from api.binance import BinanceAPI
from database.connection import DatabaseConnection
from database.queries.portfolio import PortfolioQueries


class CLI:
    def __init__(self):
        self.ticker_api = BinanceAPI()
        self.conn = DatabaseConnection().connection
        self.cursor = self.conn.cursor()

    def get_price(self, coin_id, currency):
        """Business logic"""
        return self.ticker_api.get_coin_price(coin_id, currency)


    def add_investment(self, coin_id: str, amount: float, price: float = None, currency: str = 'usd', is_sell: bool = False) -> float:
        transaction_type = "sell" if is_sell else "buy"
        adjusted_price = price if price is not None else self.get_price(coin_id, currency)

        if price is None:
            print(f"Using current price: ${adjusted_price:.2f}")

        self.cursor.execute(
            PortfolioQueries.insert(),
            (coin_id, amount, adjusted_price, currency, transaction_type)
        )

        self.conn.commit()

        return adjusted_price



