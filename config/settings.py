import os


def get_app_name() -> str:
    return os.getenv("APP_NAME", "ChangeGuard MVP")
