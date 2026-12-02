"""The AppImage build's registry edits, on throw-away files."""

import importlib.util
from pathlib import Path

BUILD = Path(__file__).resolve().parents[1] / "AppImage" / "build-appimage.py"
spec = importlib.util.spec_from_file_location("build_appimage", BUILD)
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)

HEAD = "WINE REGISTRY Version 2\n;; All keys relative to \\\\User\\\\S-1-5-21\n\n"
OFF = '"winemenubuilder.exe"=""\n'


def overrides(text):
    """The DllOverrides section's value lines."""
    out, inside = [], False
    for line in text.splitlines(keepends=True):
        if line.startswith("["):
            inside = line.startswith("[Software\\\\Wine\\\\DllOverrides]")
        elif inside and line.strip():
            out.append(line)
    return out


def test_added_to_an_existing_section(tmp_path):
    (tmp_path / "user.reg").write_text(
        HEAD + "[Software\\\\Wine\\\\DllOverrides] 1\n"
        '"d3d12"="native,builtin"\n\n'
        "[Software\\\\Wine\\\\X11 Driver] 2\n\"Decorated\"=\"Y\"\n")
    build.menu_builder_off(tmp_path)
    text = (tmp_path / "user.reg").read_text()
    assert overrides(text) == ['"d3d12"="native,builtin"\n', OFF]
    assert '\n\n[Software\\\\Wine\\\\X11 Driver] 2\n' in text


def test_an_enabled_menu_builder_is_replaced(tmp_path):
    (tmp_path / "user.reg").write_text(
        HEAD + "[Software\\\\Wine\\\\DllOverrides] 1\n"
        '"winemenubuilder.exe"="builtin"\n"d3d12"="native"\n')
    build.menu_builder_off(tmp_path)
    assert overrides((tmp_path / "user.reg").read_text()) == [OFF, '"d3d12"="native"\n']


def test_section_made_when_missing(tmp_path):
    (tmp_path / "user.reg").write_text(HEAD + "[Software\\\\Wine] 1\n\"Version\"=\"win10\"\n")
    build.menu_builder_off(tmp_path)
    text = (tmp_path / "user.reg").read_text()
    assert overrides(text) == [OFF]
    assert text.count("[Software\\\\Wine\\\\DllOverrides]") == 1


def test_running_twice_changes_nothing(tmp_path):
    (tmp_path / "user.reg").write_text(HEAD + "[Software\\\\Wine\\\\DllOverrides] 1\n\"a\"=\"b\"\n\n")
    build.menu_builder_off(tmp_path)
    once = (tmp_path / "user.reg").read_text()
    build.menu_builder_off(tmp_path)
    assert (tmp_path / "user.reg").read_text() == once
