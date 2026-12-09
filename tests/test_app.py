import json
import os
import unittest
from unittest.mock import patch

from config.settings import get_app_name
from main import app

PAYMENT_CHANGE = {
    "old_account": "123456789",
    "new_account": "987654321",
    "amount": 10000,
    "change_method": "email",
}


class SettingsTests(unittest.TestCase):
    def test_default_app_name(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(get_app_name(), "ChangeGuard MVP")

    def test_configured_app_name(self):
        with patch.dict(os.environ, {"APP_NAME": "Custom name"}):
            self.assertEqual(get_app_name(), "Custom name")


class AppTests(unittest.IsolatedAsyncioTestCase):
    async def request(self, method, path, payload=None, headers=None):
        messages = []
        body = json.dumps(payload).encode() if payload is not None else b""
        request_headers = dict(headers or {})
        if payload is not None and "content-type" not in {
            key.lower() for key in request_headers
        }:
            request_headers["Content-Type"] = "application/json"
        request_messages = [
            {"type": "http.request", "body": body, "more_body": False}
        ]

        async def receive():
            return request_messages.pop(0)

        async def send(message):
            messages.append(message)

        await app(
            {
                "type": "http",
                "asgi": {"version": "3.0"},
                "http_version": "1.1",
                "method": method,
                "scheme": "http",
                "path": path,
                "raw_path": path.encode(),
                "query_string": b"",
                "root_path": "",
                "headers": [
                    (key.lower().encode(), value.encode())
                    for key, value in request_headers.items()
                ],
                "server": ("localhost", 8000),
                "client": ("localhost", 12345),
            },
            receive,
            send,
        )

        response_body = next(
            message["body"]
            for message in messages
            if message["type"] == "http.response.body"
        )
        return messages[0]["status"], json.loads(response_body)

    async def test_health_endpoint(self):
        status, response = await self.request("GET", "/health")
        self.assertEqual(status, 200)
        self.assertEqual(response, {"status": "ok"})

    async def test_payment_change_requires_review_for_changed_account(self):
        with patch.dict(os.environ, {"PAYMENT_CHANGE_API_KEY": "test_key_123"}):
            status, response = await self.request(
                "POST",
                "/api/check-payment-change",
                PAYMENT_CHANGE,
                {"X-API-KEY": "test_key_123"},
            )

        self.assertEqual(status, 200)
        self.assertEqual(
            response,
            {"status": "review_required", "change_detected": True},
        )

    async def test_payment_change_reports_matching_accounts(self):
        payload = {**PAYMENT_CHANGE, "new_account": PAYMENT_CHANGE["old_account"]}
        with patch.dict(os.environ, {"PAYMENT_CHANGE_API_KEY": "test_key_123"}):
            status, response = await self.request(
                "POST",
                "/api/check-payment-change",
                payload,
                {"X-API-KEY": "test_key_123"},
            )

        self.assertEqual(status, 200)
        self.assertEqual(response, {"status": "no_change", "change_detected": False})

    async def test_payment_change_rejects_invalid_api_key(self):
        with patch.dict(os.environ, {"PAYMENT_CHANGE_API_KEY": "test_key_123"}):
            status, response = await self.request(
                "POST",
                "/api/check-payment-change",
                PAYMENT_CHANGE,
                {"X-API-KEY": "wrong_key"},
            )

        self.assertEqual(status, 401)
        self.assertEqual(response, {"detail": "Invalid or missing API key"})

    async def test_payment_change_rejects_unconfigured_api_key(self):
        with patch.dict(os.environ, {}, clear=True):
            status, response = await self.request(
                "POST",
                "/api/check-payment-change",
                PAYMENT_CHANGE,
                {"X-API-KEY": "test_key_123"},
            )

        self.assertEqual(status, 503)
        self.assertEqual(response, {"detail": "Payment change API is not configured"})
