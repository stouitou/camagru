from contextlib import contextmanager
import psycopg
from typing import Generator
from app.config import \
    POSTGRES_HOST, \
    POSTGRES_DB, \
    POSTGRES_USER, \
    POSTGRES_PASSWORD


@contextmanager
def get_connection(
    ) -> Generator[psycopg.Connection, None, None]:

    with psycopg.connect(
        host=POSTGRES_HOST,
        dbname=POSTGRES_DB,
        user=POSTGRES_USER,
        password=POSTGRES_PASSWORD
    ) as connection:

        yield connection
