"""The installer's dialogs ignore the keyboard just after appearing, and an
offer to install Affinity that is turned down says so in the log."""
import importlib.util
import os
import time
import types
from pathlib import Path

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
pytest.importorskip("PyQt6", reason="importing the installer would try to pip-install PyQt6")

from PyQt6.QtCore import Qt  # noqa: E402
from PyQt6.QtTest import QTest  # noqa: E402
from PyQt6.QtWidgets import QApplication, QMessageBox  # noqa: E402

MODULE_PATH = Path(__file__).resolve().parents[1] / "AffinityScripts" / "AffinityLinuxInstaller.py"


@pytest.fixture(scope="module")
def ali():
    spec = importlib.util.spec_from_file_location("ali_keyguard", MODULE_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def guard(ali):
    app = QApplication.instance() or QApplication([])
    g = ali.install_key_guard(app)
    saved = g.seconds
    yield g
    g.seconds = saved


def _question():
    box = QMessageBox(QMessageBox.Icon.Question, "Install Affinity now?", "Install it now?",
                      QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
    box.setDefaultButton(QMessageBox.StandardButton.Yes)
    answers = []
    box.finished.connect(answers.append)
    box.show()
    QApplication.processEvents()
    return box, answers


@pytest.mark.parametrize("key", [Qt.Key.Key_Return, Qt.Key.Key_Space, Qt.Key.Key_Escape, Qt.Key.Key_N])
def test_a_keystroke_right_after_it_appears_is_dropped(guard, key):
    guard.seconds = 30
    box, answers = _question()
    QTest.keyClick(box.focusWidget() or box, key)
    QApplication.processEvents()
    assert box.isVisible() and answers == []
    box.done(0)


def test_the_keyboard_works_once_the_guard_has_passed(guard):
    guard.seconds = 0.2
    box, answers = _question()
    time.sleep(0.3)
    QTest.keyClick(box.focusWidget() or box, Qt.Key.Key_Return)
    QApplication.processEvents()
    assert answers and not box.isVisible()


def test_a_click_is_never_held_back(guard):
    guard.seconds = 30
    box, answers = _question()
    QTest.mouseClick(box.button(QMessageBox.StandardButton.No), Qt.MouseButton.LeftButton)
    QApplication.processEvents()
    assert answers and not box.isVisible()


def test_declining_the_install_is_logged(ali, monkeypatch):
    monkeypatch.setattr(ali.QMessageBox, "question",
                        staticmethod(lambda *a, **k: ali.QMessageBox.StandardButton.No))
    logged = []
    gui = types.SimpleNamespace(log=lambda m, level="info": logged.append((level, m)),
                                AFFINITY_NOT_INSTALLED=ali.AffinityInstallerGUI.AFFINITY_NOT_INSTALLED)
    ali.AffinityInstallerGUI._ask_and_install_affinity(gui)
    assert logged and logged[0][0] == "warning"
    assert "Affinity was not installed" in logged[0][1] and "was No" in logged[0][1]
