import os
<<<<<<< HEAD

=======
>>>>>>> 6542546d8b528786a6ecc4476a0ef91855ffc9cc
import psycopg2
from psycopg2.extensions import connection


def get_connection() -> connection:
    host = os.getenv("POSTGRES_HOST", "localhost")
    port = int(os.getenv("POSTGRES_PORT", "3308"))
    dbname = os.getenv("POSTGRES_DB", "aviation_db")
    user = os.getenv("POSTGRES_USER", "postgres")
    password = os.environ["POSTGRES_PASSWORD"]

    return psycopg2.connect(
        host=host,
        port=port,
        dbname=dbname,
        user=user,
        password=password,
<<<<<<< HEAD
    )
=======
    )
>>>>>>> 6542546d8b528786a6ecc4476a0ef91855ffc9cc
