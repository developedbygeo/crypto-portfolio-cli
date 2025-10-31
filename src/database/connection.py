import sqlite3
from pathlib import Path

from database.queries.portfolio import PortfolioQueries
from utils.path_resolver import PathResolver


class DatabaseConnection:
    _instance = None
    _connection = None
    _portfolio_path = "database/investments.db"


    def __new__(cls, db_path="data/crypto.db"):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize()
        return cls._instance

    def _initialize(self):
        path_resolver = PathResolver()
        database_path = path_resolver.resolve_path(self._portfolio_path)

        Path(database_path).parent.mkdir(parents=True, exist_ok=True)

        self._connection = sqlite3.connect(database_path, check_same_thread=False)
        self._connection.row_factory = sqlite3.Row
        self._create_tables()

    def _create_tables(self):
        cursor = self.connection.cursor()

        cursor.execute(PortfolioQueries.create_required_tables())

        self.connection.commit()

    @property
    def connection(self):
        return self._connection