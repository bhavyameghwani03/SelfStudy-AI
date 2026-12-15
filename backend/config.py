import os


def database_url() -> str:
    return os.environ["SELFSTUDY_DATABASE_URL"]
