"""The top bar's Sponsor button opens jfacemyer's GitHub Sponsors page, and
only that: the manager is his work, so ryzendew's installer links stay in the
installer's own Donate dialog."""
import types
from pathlib import Path

import AffinityLinuxManager as app


def test_the_sponsor_page_is_jfacemyers():
    assert app.SPONSOR_URL == "https://github.com/sponsors/jfacemyer"


def test_the_button_opens_it(monkeypatch):
    opened = []
    monkeypatch.setattr(app.QDesktopServices, "openUrl",
                        lambda url: opened.append(url.toString()) or True)
    w = types.SimpleNamespace()
    app.ManagerWindow.open_sponsor_page(w)
    assert opened == ["https://github.com/sponsors/jfacemyer"]


def test_no_browser_shows_the_address(monkeypatch):
    told = []
    monkeypatch.setattr(app.QDesktopServices, "openUrl", lambda url: False)
    monkeypatch.setattr(app.QMessageBox, "information",
                        lambda parent, title, text: told.append(text))
    app.ManagerWindow.open_sponsor_page(types.SimpleNamespace())
    assert told and app.SPONSOR_URL in told[0]


def test_no_ryzendew_links_in_the_manager_window():
    source = Path(app.__file__).read_text()
    assert "ko-fi.com/tlv" not in source and "gamedev1909" not in source
