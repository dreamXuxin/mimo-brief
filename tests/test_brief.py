from __future__ import annotations

import json
import unittest
from unittest.mock import MagicMock, patch

from mimo_brief.brief import BriefInput, build_messages, render_dry_run
from mimo_brief.client import ChatClient


class BriefTests(unittest.TestCase):
    def test_build_messages_includes_items_and_structure(self) -> None:
        messages = build_messages(
            BriefInput(
                title="测试简报",
                items=("完成 API 接入", "补充 README"),
            )
        )

        self.assertEqual(messages[0]["role"], "system")
        self.assertIn("完成 API 接入", messages[1]["content"])
        self.assertIn("下一步行动", messages[1]["content"])

    def test_empty_items_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            build_messages(BriefInput(title="测试", items=()))

    def test_dry_run_renders_roles(self) -> None:
        output = render_dry_run([{"role": "user", "content": "hello"}])
        self.assertEqual(output, "[user]\nhello")


class ChatClientTests(unittest.TestCase):
    @patch("urllib.request.urlopen")
    def test_complete_posts_chat_completion_payload(self, urlopen: MagicMock) -> None:
        response = MagicMock()
        response.__enter__.return_value.read.return_value = json.dumps(
            {"choices": [{"message": {"content": "生成结果"}}]}
        ).encode("utf-8")
        urlopen.return_value = response

        client = ChatClient(api_key="test-key", base_url="https://api.example.com/v1", model="mimo-chat")
        result = client.complete([{"role": "user", "content": "hi"}], temperature=0.2)

        self.assertEqual(result, "生成结果")
        request = urlopen.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.example.com/v1/chat/completions")
        payload = json.loads(request.data.decode("utf-8"))
        self.assertEqual(payload["model"], "mimo-chat")
        self.assertEqual(payload["temperature"], 0.2)


if __name__ == "__main__":
    unittest.main()

