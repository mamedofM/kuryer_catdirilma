import json
import logging

from fastapi.testclient import TestClient

from src.logging_config import JsonFormatter
from src.main import app


class ListHandler(logging.Handler):
    def __init__(self):
        super().__init__()
        self.records = []

    def emit(self, record):
        self.records.append(record)


def test_json_formatter_outputs_valid_json():
    record = logging.LogRecord("app", logging.INFO, "file.py", 1, "hello", None, None)
    record.extra_data = {"path": "/health", "status": 200}

    result = json.loads(JsonFormatter().format(record))

    assert result["message"] == "hello"
    assert result["level"] == "INFO"
    assert result["path"] == "/health"
    assert result["status"] == 200


def test_request_is_logged_with_path_and_status():
    handler = ListHandler()
    request_logger = logging.getLogger("app.requests")
    request_logger.addHandler(handler)

    TestClient(app).get("/health")

    request_logger.removeHandler(handler)
    assert len(handler.records) == 1
    assert handler.records[0].extra_data["path"] == "/health"
    assert handler.records[0].extra_data["status"] == 200
