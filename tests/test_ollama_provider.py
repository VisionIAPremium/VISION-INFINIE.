import json
import os
import unittest
from io import BytesIO
from unittest.mock import patch, MagicMock

from core.ai.config import build_provider
from core.ai.provider import LocalContextProvider, OllamaProvider


class OllamaProviderTests(unittest.TestCase):
    @patch("core.ai.provider.urlopen")
    def test_sends_non_streaming_chat_request(self, mock_urlopen):
        response = MagicMock()
        response.__enter__.return_value.read.return_value = json.dumps(
            {"message": {"content": "Réponse locale"}}
        ).encode("utf-8")
        mock_urlopen.return_value = response

        provider = OllamaProvider("http://127.0.0.1:11434/", "test-model")
        result = provider.generate("Bonjour", [{"title": "Doc", "content": "Contexte"}])

        self.assertEqual(result, "Réponse locale")
        request = mock_urlopen.call_args.args[0]
        self.assertEqual(request.full_url, "http://127.0.0.1:11434/api/chat")
        body = json.loads(request.data.decode("utf-8"))
        self.assertEqual(body["model"], "test-model")
        self.assertFalse(body["stream"])

    @patch("core.ai.provider.urlopen")
    def test_rejects_unexpected_response(self, mock_urlopen):
        response = MagicMock()
        response.__enter__.return_value.read.return_value = b'{"unexpected": true}'
        mock_urlopen.return_value = response
        with self.assertRaises(RuntimeError):
            OllamaProvider("http://127.0.0.1:11434", "test-model").generate("test", [])

    def test_config_selects_ollama(self):
        with patch.dict(os.environ, {
            "VISION_INFINIE_PROVIDER": "ollama",
            "VISION_INFINIE_MODEL": "test-model",
        }, clear=False):
            provider = build_provider()
        self.assertIsInstance(provider, OllamaProvider)
        self.assertEqual(provider.base_url, "http://127.0.0.1:11434")

    def test_default_remains_deterministic_local(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertIsInstance(build_provider(), LocalContextProvider)


if __name__ == "__main__":
    unittest.main()
