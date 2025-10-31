class PortfolioQueries:

    @staticmethod
    def create_required_tables():
        return """
        CREATE TABLE IF NOT EXISTS investments(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                coin_id TEXT NOT NULL,
                amount REAL NOT NULL,
                price REAL NOT NULL,
                currency TEXT NOT NULL DEFAULT 'usd',
                transaction_type TEXT NOT NULL CHECK(transaction_type IN ('buy', 'sell')),
                transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """

    @staticmethod
    def insert():
        return """
        INSERT INTO investments (coin_id, amount, price, currency, transaction_type)
        VALUES (?, ?, ?, ?, ?) 
        """


