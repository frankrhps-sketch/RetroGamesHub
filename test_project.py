import sqlite3
import pytest
import config
from project import allowed_file, init_db, resolve_console_core


def test_allowed_file():
    assert allowed_file("mario.nes", {"nes", "snes", "gba"}) is True
    assert allowed_file("ZELDA.GBA", {"nes", "snes", "gba"}) is True
    assert allowed_file("virus.exe", {"nes", "snes", "gba"}) is False
    assert allowed_file("noextension", {"nes", "snes", "gba"}) is False


def test_resolve_console_core():
    first_console = next(iter(config.SUPPORTED_CONSOLES))
    assert resolve_console_core(first_console) == (
        first_console,
        config.SUPPORTED_CONSOLES[first_console],
    )
    assert resolve_console_core("custom", "Atari 2600", "Stella") == (
        "Atari 2600",
        "stella",
    )
    with pytest.raises(ValueError):
        resolve_console_core("invalid_console")
    with pytest.raises(ValueError):
        resolve_console_core("custom", "", "stella")


def test_init_db(tmp_path, monkeypatch):
    test_db = tmp_path / "test_games.db"
    monkeypatch.setattr(config, "DATABASE_PATH", str(test_db))
    init_db()

    conn = sqlite3.connect(test_db)
    cursor = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='games';"
    )
    assert cursor.fetchone() is not None
    conn.close()
