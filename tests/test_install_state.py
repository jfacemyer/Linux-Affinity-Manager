"""The status area says where a prefix's install stands, and Continue takes
the next step -- from the prefix itself, so it holds after a restart."""
import importlib.util
import os
import types
from pathlib import Path

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
pytest.importorskip("PyQt6", reason="importing the installer would try to pip-install PyQt6")

MODULE_PATH = Path(__file__).resolve().parents[1] / "AffinityScripts" / "AffinityLinuxInstaller.py"

DOTNET48 = ('[Software\\\\Microsoft\\\\NET Framework Setup\\\\NDP\\\\v4\\\\Full] 1\n'
            '"Install"=dword:00000001\n"Release"=dword:00080ff4\n')


@pytest.fixture(scope="module")
def ali():
    spec = importlib.util.spec_from_file_location("ali_state", MODULE_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def gui(ali, tmp_path):
    g = types.SimpleNamespace(directory=str(tmp_path), operation_in_progress=False,
                              current_operation=None, calls=[], logged=[])
    G = ali.AffinityInstallerGUI
    for name in ("install_state", "show_install_state", "continue_install",
                 "_check_winetricks_component", "has_dotnet48_runtime",
                 "_winetricks_logged_verbs", "get_wine_path", "get_wine_dir"):
        setattr(g, name, types.MethodType(getattr(G, name), g))
    g.log = lambda m, level="info": g.logged.append(m)
    for step in ("one_click_setup", "install_winetricks_deps",
                 "_continue_install_affinity", "install_aol_loader"):
        setattr(g, step, (lambda s: lambda: g.calls.append(s))(step))
    return g


def touch(path, text=""):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def wine(p):
    touch(p / "ElementalWarriorWine" / "bin" / "wine")


def components(p):
    touch(p / "system.reg", DOTNET48)
    for f in ("windows/Fonts/arial.ttf", "windows/Fonts/tahoma.ttf",
              "windows/system32/vcruntime140.dll", "windows/system32/msxml3.dll",
              "windows/system32/msxml6.dll"):
        touch(p / "drive_c" / f)


def affinity(p, fixes=False):
    app = p / "drive_c" / "Program Files" / "Affinity" / "Affinity"
    touch(app / "Affinity.exe")
    if fixes:
        touch(app / "aol-loader.dll")
        touch(app / "aol-bootstrap.dll")


def test_the_steps_in_order(gui, tmp_path):
    p = tmp_path
    assert gui.install_state()[2] == "one_click_setup"
    wine(p)
    text, _, method = gui.install_state()
    assert method == "install_winetricks_deps" and ".NET Framework 4.8" in text
    components(p)
    text, _, method = gui.install_state()
    assert method == "_continue_install_affinity" and "not installed yet" in text
    affinity(p)
    assert gui.install_state()[2] == "install_aol_loader"
    affinity(p, fixes=True)
    assert gui.install_state() == ("Affinity is installed and ready.", None, None)


def test_continue_takes_the_next_step_and_says_so(gui, tmp_path):
    wine(tmp_path)
    components(tmp_path)
    gui.continue_install()
    assert gui.calls == ["_continue_install_affinity"]
    assert gui.logged == ["Continuing the install: install Affinity"]


def test_continue_does_nothing_while_something_runs(gui):
    gui.operation_in_progress = True
    gui.continue_install()
    assert gui.calls == []


def test_the_row_offers_continue_only_when_there_is_a_next_step(ali, gui, tmp_path):
    from PyQt6.QtWidgets import QApplication, QLabel, QPushButton
    app = QApplication.instance() or QApplication([])  # noqa: F841 -- kept alive
    gui.install_state_label, gui.continue_btn = QLabel(), QPushButton()
    gui.system_status_label, gui.status_text_label = QLabel(), QLabel()
    gui.HEADER_STATES = ali.AffinityInstallerGUI.HEADER_STATES
    gui._show_header_state = types.MethodType(ali.AffinityInstallerGUI._show_header_state, gui)
    gui.show_install_state()
    assert "Next: set up Wine" in gui.install_state_label.text()
    assert gui.status_text_label.text() == "Not Ready"
    assert not gui.continue_btn.isHidden() and gui.continue_btn.isEnabled()

    gui.operation_in_progress, gui.current_operation = True, "One-Click Full Setup"
    gui.show_install_state()
    assert "Working: One-Click Full Setup." in gui.install_state_label.text()
    assert not gui.continue_btn.isEnabled()

    gui.operation_in_progress = False
    wine(tmp_path), components(tmp_path), affinity(tmp_path, fixes=True)
    gui.show_install_state()
    assert gui.install_state_label.text() == "Affinity is installed and ready."
    assert gui.status_text_label.text() == "Ready"
    assert gui.continue_btn.isHidden()


def test_the_header_names_what_is_missing(ali, gui, tmp_path):
    from PyQt6.QtWidgets import QApplication, QLabel, QPushButton
    app = QApplication.instance() or QApplication([])  # noqa: F841 -- kept alive
    gui.install_state_label, gui.continue_btn = QLabel(), QPushButton()
    gui.system_status_label, gui.status_text_label = QLabel(), QLabel()
    gui.HEADER_STATES = ali.AffinityInstallerGUI.HEADER_STATES
    gui._show_header_state = types.MethodType(ali.AffinityInstallerGUI._show_header_state, gui)
    wine(tmp_path), components(tmp_path)
    gui.show_install_state()
    assert gui.status_text_label.text() == "Affinity not installed"
    assert "Next: install Affinity." in gui.status_text_label.toolTip()
