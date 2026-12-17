"""HTTP API tests for the local VISION INFINIE service."""
from __future__ import annotations

import json
import threading
import unittest
from http.server import HTTPServer
from urllib.request import urlopen

from app import VisionHandler


class PlatformApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), VisionHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def test_health_endpoint(self):
        with urlopen(self.base_url + "/health", timeout=3) as response:
            payload = json.loads(response.read().decode("utf-8"))
            self.assertEqual(response.status, 200)
            self.assertEqual(payload["status"], "ok")

    def test_platform_registry_endpoint_returns_eight_platforms(self):
        with urlopen(self.base_url + "/platforms", timeout=3) as response:
            payload = json.loads(response.read().decode("utf-8"))
            self.assertEqual(response.status, 200)
            self.assertEqual(payload["registry_status"], "valid")
            self.assertEqual(payload["platform_count"], 8)
            self.assertFalse(payload["operational_claim"])
            self.assertEqual(len(payload["platforms"]), 8)

    def test_unknown_endpoint_returns_404(self):
        from urllib.error import HTTPError
        with self.assertRaises(HTTPError) as error:
            urlopen(self.base_url + "/not-found", timeout=3)
        self.assertEqual(error.exception.code, 404)


if __name__ == "__main__":
    unittest.main()
