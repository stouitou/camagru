from contextlib import contextmanager
import psycopg
from typing import Generator
import app.config as config

@contextmanager
def get_connection() -> Generator[psycopg.Connection, None, None]:

    with psycopg.connect(
        host=config.POSTGRES_HOST,
        dbname=config.POSTGRES_DB,
        user=config.POSTGRES_USER,
        password=config.POSTGRES_PASSWORD
    ) as connection:

        yield connection
