import json
import os
import unittest
from unittest.mock import patch

from config.settings import get_app_name
from main import app


class SettingsTests(unittest.TestCase):
    def test_default_app_name(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(get_app_name(), "ChangeGuard MVP")

    def test_configured_app_name(self):
        with patch.dict(os.environ, {"APP_NAME": "Custom name"}):
            self.assertEqual(get_app_name(), "Custom name")


class AppTests(unittest.IsolatedAsyncioTestCase):
    async def test_health_endpoint(self):
        messages = []

        async def receive():
            return {"type": "http.request", "body": b"", "more_body": False}

        async def send(message):
            messages.append(message)

        await app(
            {
                "type": "http",
                "asgi": {"version": "3.0"},
                "http_version": "1.1",
                "method": "GET",
                "scheme": "http",
                "path": "/health",
                "raw_path": b"/health",
                "query_string": b"",
                "root_path": "",
                "headers": [],
                "server": ("localhost", 8000),
                "client": ("localhost", 12345),
            },
            receive,
            send,
        )

        self.assertEqual(messages[0]["status"], 200)
        self.assertEqual(json.loads(messages[1]["body"]), {"status": "ok"})
