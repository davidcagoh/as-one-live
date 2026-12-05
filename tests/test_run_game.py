import os
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from as_one.config import load_env_file, resolve_api_key


class LoadEnvFileTests(TestCase):
    def test_loads_quoted_export_without_replacing_environment(self) -> None:
        with TemporaryDirectory() as directory:
            path = Path(directory) / ".env"
            path.write_text(
                "# comment\nexport OLLAMA_API_KEY='from-file'\n"
                "EXISTING_KEY=from-file\n",
                encoding="utf-8",
            )
            with patch.dict(
                os.environ, {"EXISTING_KEY": "from-environment"}, clear=True
            ):
                load_env_file(path)
                self.assertEqual(os.environ["OLLAMA_API_KEY"], "from-file")
                self.assertEqual(os.environ["EXISTING_KEY"], "from-environment")

    def test_missing_file_is_ignored(self) -> None:
        load_env_file(Path("/definitely/missing/as-one.env"))


class ResolveApiKeyTests(TestCase):
    def test_ollama_endpoint_uses_ollama_key(self) -> None:
        with patch.dict(
            os.environ,
            {"OLLAMA_API_KEY": "ollama-test", "OPENAI_API_KEY": "openai-test"},
            clear=True,
        ):
            self.assertEqual(
                resolve_api_key(None, "https://ollama.com/v1"),
                "ollama-test",
            )

    def test_openai_endpoint_prefers_openai_key(self) -> None:
        with patch.dict(
            os.environ,
            {"OLLAMA_API_KEY": "ollama-test", "OPENAI_API_KEY": "openai-test"},
            clear=True,
        ):
            self.assertEqual(
                resolve_api_key(None, "https://api.openai.com/v1"),
                "openai-test",
            )
