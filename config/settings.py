import os

from dotenv import load_dotenv

load_dotenv()


def get_app_name() -> str:
    return os.getenv("APP_NAME", "ChangeGuard MVP")


def get_payment_change_api_key() -> str | None:
    return os.getenv("PAYMENT_CHANGE_API_KEY")
