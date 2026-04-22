import base64
from io import BytesIO
from pathlib import Path
import sys

import pytest


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import Codex.app as app_module


@pytest.fixture()
def isolated_storage(tmp_path, monkeypatch):
    data_dir = tmp_path / "data"
    upload_dir = tmp_path / "uploads"
    store_file = data_dir / "conversations.json"

    monkeypatch.setattr(app_module, "DATA_DIR", data_dir)
    monkeypatch.setattr(app_module, "UPLOAD_DIR", upload_dir)
    monkeypatch.setattr(app_module, "CONVERSATIONS_FILE", store_file)
    app_module.ensure_storage()
    return data_dir, upload_dir, store_file


def create_client():
    app = app_module.create_app()
    return app.test_client()


def test_models_endpoint_returns_both_provider_groups(isolated_storage):
    client = create_client()
    response = client.get("/api/models")
    data = response.get_json()

    assert response.status_code == 200
    assert data["default_provider"] == "newapi"
    assert data["default_model"] == "gpt-5.4"
    assert "newapi" in data["providers"]
    assert "claude" in data["providers"]
    assert "gpt-5.4" in data["providers"]["newapi"]["models"]
    assert "claude-opus-4-6" in data["providers"]["claude"]["models"]


def test_index_page_contains_sidebar_upload_and_chat_layout(isolated_storage):
    client = create_client()
    response = client.get("/")
    html = response.data.decode("utf-8")

    assert response.status_code == 200
    assert "codex-app" in html
    assert "history-list" in html
    assert "upload-input" in html
    assert "provider-select" in html
    assert "model-select" in html
    assert "会话历史" in html
    assert "服务商" in html
    assert "模型" in html
    assert "上传文件" in html


def test_frontend_script_uses_history_and_upload_flow():
    script = Path("Codex/static/app.js").read_text(encoding="utf-8")

    assert "currentConversationId" in script
    assert "pendingAttachments" in script
    assert "loadConversations" in script
    assert "deleteConversation" in script
    assert "uploadFiles" in script
    assert "streamingSession.renderer.append(event.delta)" in script
    assert "renderFinalMarkdown" not in script


def test_template_and_styles_support_full_height_and_sidebar():
    html = Path("Codex/templates/index.html").read_text(encoding="utf-8")
    css = Path("Codex/static/styles.css").read_text(encoding="utf-8")

    assert 'type="module"' in html
    assert "incremark-renderer.bundle.js" not in html
    assert ".codex-app" in css
    assert "height: calc(100vh - 24px);" in css
    assert "grid-template-columns: 320px minmax(0, 1fr);" in css
    assert "scroll-behavior: auto" in css


def test_conversation_crud_endpoints(isolated_storage):
    client = create_client()

    created = client.post("/api/conversations", json={"title": "测试会话"}).get_json()["conversation"]
    conversation_id = created["id"]

    listed = client.get("/api/conversations").get_json()["conversations"]
    assert any(item["id"] == conversation_id for item in listed)

    detail = client.get(f"/api/conversations/{conversation_id}").get_json()["conversation"]
    assert detail["id"] == conversation_id
    assert detail["title"] in {"测试会话", "未命名会话"}

    deleted = client.delete(f"/api/conversations/{conversation_id}")
    assert deleted.status_code == 200

    missing = client.get(f"/api/conversations/{conversation_id}")
    assert missing.status_code == 404


def test_upload_endpoint_returns_attachment_metadata(isolated_storage):
    _, upload_dir, _ = isolated_storage
    client = create_client()

    response = client.post(
        "/api/upload",
        data={"file": (BytesIO(b"hello"), "demo.txt")},
        content_type="multipart/form-data",
    )
    data = response.get_json()

    assert response.status_code == 200
    assert data["attachment"]["name"] == "demo.txt"
    assert data["attachment"]["kind"] == "file"
    assert data["attachment"]["size"] == 5
    assert data["attachment"]["url"].startswith("/uploads/")
    assert Path(data["attachment"]["local_path"]).exists()
    assert upload_dir.exists()


def test_upload_image_without_extension_is_still_classified_as_image(isolated_storage):
    client = create_client()
    response = client.post(
        "/api/upload",
        data={"file": (BytesIO(b"\x89PNG\r\n\x1a\n"), "screenshot", "image/png")},
        content_type="multipart/form-data",
    )
    data = response.get_json()

    assert response.status_code == 200
    assert data["attachment"]["mime"].startswith("image/")
    assert data["attachment"]["kind"] == "image"


def test_newapi_file_attachment_is_converted_to_file_content_part(isolated_storage):
    _, upload_dir, _ = isolated_storage
    sample = upload_dir / "sample.txt"
    sample.write_bytes(b"abc123")

    messages = [
        {
            "role": "user",
            "content": "Please read file",
            "attachments": [
                {
                    "kind": "file",
                    "name": "sample.txt",
                    "local_path": str(sample),
                    "mime": "text/plain",
                }
            ],
        }
    ]

    normalized = app_module.normalize_messages_for_provider("newapi", messages)
    assert isinstance(normalized[0]["content"], list)
    file_parts = [item for item in normalized[0]["content"] if item.get("type") == "file"]
    assert len(file_parts) == 1
    assert file_parts[0]["file"]["filename"] == "sample.txt"
    assert file_parts[0]["file"]["file_data"] == base64.b64encode(b"abc123").decode("ascii")


def test_non_newapi_file_attachment_falls_back_to_filename_text(isolated_storage):
    _, upload_dir, _ = isolated_storage
    sample = upload_dir / "sample2.txt"
    sample.write_bytes(b"hello")

    messages = [
        {
            "role": "user",
            "content": "Please read file",
            "attachments": [
                {
                    "kind": "file",
                    "name": "sample2.txt",
                    "local_path": str(sample),
                    "mime": "text/plain",
                }
            ],
        }
    ]

    normalized = app_module.normalize_messages_for_provider("claude", messages)
    assert isinstance(normalized[0]["content"], str)
    assert "sample2.txt" in normalized[0]["content"]


def test_chat_stream_returns_meta_and_chunk_events(isolated_storage, monkeypatch):
    client = create_client()

    def fake_stream(provider_id, model, messages):
        assert provider_id == "newapi"
        assert model == "gpt-5.4"
        assert messages == [{"role": "user", "content": "Hi", "attachments": []}]
        yield {"type": "chunk", "delta": "Hello"}
        yield {"type": "done"}

    monkeypatch.setattr("Codex.app.stream_provider_response", fake_stream)

    response = client.post(
        "/api/chat/stream",
        json={
            "provider": "newapi",
            "model": "gpt-5.4",
            "messages": [{"role": "user", "content": "Hi", "attachments": []}],
        },
    )
    body = response.data.decode("utf-8")

    assert response.status_code == 200
    assert '"type": "meta"' in body
    assert '"type": "chunk"' in body
    assert '"delta": "Hello"' in body
    assert '"type": "done"' in body


def test_chat_stream_surfaces_provider_errors(isolated_storage, monkeypatch):
    client = create_client()

    def fake_stream(provider_id, model, messages):
        yield {"type": "error", "message": "Upstream unavailable"}
        yield {"type": "done"}

    monkeypatch.setattr("Codex.app.stream_provider_response", fake_stream)

    response = client.post(
        "/api/chat/stream",
        json={
            "provider": "claude",
            "model": "claude-opus-4-6",
            "messages": [{"role": "user", "content": "Hi", "attachments": []}],
        },
    )
    body = response.data.decode("utf-8")

    assert response.status_code == 200
    assert '"type": "error"' in body
    assert "Upstream unavailable" in body
