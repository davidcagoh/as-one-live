import io
import json
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from as_one.batch import build_player_factory, load_players_config

ROOT = Path(__file__).resolve().parents[1]
PANEL = (
    ROOT / "experiments/cazalets-2025/model-replications/"
    "glm-5.3-panel/panel.json"
)


class GLMPanelConfigTests(TestCase):
    def test_panel_freezes_ten_arm_design(self) -> None:
        panel = json.loads(PANEL.read_text(encoding="utf-8"))

        self.assertEqual(panel["model"], "glm-5.3")
        self.assertEqual(panel["provider"], "ollama")
        self.assertEqual(panel["base_url"], "https://ollama.com/v1")
        self.assertEqual(panel["decoding"], {
            "temperature": 1.0,
            "reasoning_effort": "low",
            "max_tokens": 2048,
        })
        self.assertEqual(panel["pricing"], {
            "id": "ollama-glm-5.3-2026-12-06",
            "input_per_million": 1.4,
            "cached_input_per_million": 0.26,
            "output_per_million": 4.4,
        })
        self.assertEqual(panel["stages"], [5, 39, 132, 261])
        self.assertEqual(len(panel["arms"]), 10)
        self.assertEqual(
            len({arm["run_id"] for arm in panel["arms"]}), 10,
        )
        self.assertEqual(
            len({arm["results_root"] for arm in panel["arms"]}), 10,
        )
        self.assertEqual(
            {(arm["dyad"], arm["initialization"])
             for arm in panel["arms"]},
            {
                (dyad, initialization)
                for dyad in (
                    "glm-glm",
                    "sol-glm",
                    "glm-sol",
                    "deepseek-glm",
                    "glm-deepseek",
                )
                for initialization in ("free_choice", "fixed_start")
            },
        )

    def test_all_player_configs_use_the_frozen_glm_settings(self) -> None:
        panel = json.loads(PANEL.read_text(encoding="utf-8"))
        configs = {
            arm["players_config"]: load_players_config(ROOT / arm["players_config"])
            for arm in panel["arms"]
        }
        self.assertEqual(len(configs), 5)
        for path, config in configs.items():
            self.assertIn("glm-5.3", {
                config["player_a"]["model"],
                config["player_b"]["model"],
            }, path)
            for role in ("player_a", "player_b"):
                player = config[role]
                if player["model"] != "glm-5.3":
                    continue
                self.assertEqual(player["provider"], "ollama")
                self.assertEqual(player["base_url"], "https://ollama.com/v1")
                self.assertEqual(player["api_key_env"], "OLLAMA_API_KEY")
                self.assertEqual(player["decoding"], panel["decoding"])
                self.assertEqual(player["pricing"], panel["pricing"])

    def test_glm_payload_sends_temperature_reasoning_and_token_cap(self) -> None:
        panel = json.loads(PANEL.read_text(encoding="utf-8"))
        config = load_players_config(
            ROOT / panel["arms"][0]["players_config"]
        )
        factory = build_player_factory(
            config, {"A": "test", "B": "test"},
        )
        player, _ = factory()
        body = {
            "choices": [{
                "message": {"content": "pet"},
                "finish_reason": "stop",
            }],
            "usage": {
                "prompt_tokens": 10,
                "completion_tokens": 4,
            },
        }
        response = io.BytesIO(json.dumps(body).encode())
        response.__enter__ = lambda self: self
        response.__exit__ = lambda self, *args: None
        captured = {}

        def open_request(request, timeout):
            captured.update(json.loads(request.data))
            return response

        with patch(
            "as_one.players.llm.urllib.request.urlopen",
            side_effect=open_request,
        ):
            player({
                "words_in_play": ("dog", "cat"),
                "used": ["dog", "cat"],
            })

        self.assertEqual(captured["model"], "glm-5.3")
        self.assertEqual(captured["temperature"], 1.0)
        self.assertEqual(captured["reasoning_effort"], "low")
        self.assertEqual(captured["max_tokens"], 2048)
