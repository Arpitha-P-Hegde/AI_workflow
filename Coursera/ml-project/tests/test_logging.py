import os

from src.logger_config import logger


def test_logging_creates_file(tmp_path, monkeypatch):
    log_file = tmp_path / "test_app.log"
    monkeypatch.setenv("LOG_PATH", str(log_file))
    # reimport logger config freshly
    import importlib
    import src.logger_config as lc
    importlib.reload(lc)
    lc.logger.info("hello")
    assert log_file.exists()
    content = log_file.read_text()
    assert "hello" in content
