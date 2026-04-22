from pathlib import Path
import sys
from unittest.mock import Mock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import main


def test_build_chat_payload_uses_model_and_messages():
    messages = [{"role": "user", "content": "hello"}]

    payload = main.build_chat_payload(messages)

    assert payload == {
        "model": "gpt-5.4",
        "messages": messages,
    }


@pytest.mark.parametrize("value", ["quit", "QUIT", "exit", "  exit  ", ""])
def test_should_exit_accepts_common_exit_commands(value):
    assert main.should_exit(value) is True


def test_run_chat_loop_prints_reply_and_stops_on_quit(monkeypatch, capsys):
    inputs = iter(["你好", "quit"])
    fake_request = Mock(return_value="你好，我在。")

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.run_chat_loop(request_func=fake_request)

    output = capsys.readouterr().out

    assert "连续聊天模式" in output
    assert "Assistant: 你好，我在。" in output
    fake_request.assert_called_once_with(
        [
            {"role": "system", "content": main.SYSTEM_PROMPT},
            {"role": "user", "content": "你好"},
        ]
    )


def test_request_chat_completion_surfaces_upstream_error_message():
    class FakeResponse:
        status_code = 401
        text = '{"error":{"message":"Invalid token","type":"new_api_error"}}'

        def raise_for_status(self):
            import requests

            raise requests.HTTPError("401 Client Error: Unauthorized for url", response=self)

        def json(self):
            return {"error": {"message": "Invalid token", "type": "new_api_error"}}

    class FakeSession:
        @staticmethod
        def post(*args, **kwargs):
            return FakeResponse()

    with pytest.raises(RuntimeError) as exc_info:
        main.request_chat_completion(
            [{"role": "user", "content": "hello"}],
            session=FakeSession(),
        )

    assert "401" in str(exc_info.value)
    assert "Invalid token" in str(exc_info.value)
