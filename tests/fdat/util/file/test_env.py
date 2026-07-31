import os
import pytest

from fdat.util.file.env import load_env


def test_load_env(tmp_path, monkeypatch):
    env_file = tmp_path / ".env"
    env_file.write_text(
        """
        # comment
        API_KEY=test-key
        """
    )

    monkeypatch.delenv("API_KEY", raising=False)

    load_env(env_file)

    assert os.environ["API_KEY"] == "test-key"


def test_load_env_missing_file_does_nothing(tmp_path):
    load_env(tmp_path / "missing.env")
