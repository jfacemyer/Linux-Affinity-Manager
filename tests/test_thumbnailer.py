"""The document types and the file-manager thumbnailer.

The thumbnailer is one Exec= line, run here the way a file manager runs it,
on a stand-in Affinity document. Installing is run against a throw-away HOME
with the database tool stubbed, so the real ~/.local/share is never touched.
"""

import importlib.util
import shlex
import struct
import subprocess
import sys
import zlib
from pathlib import Path

import pytest

pytest.importorskip(
    "PyQt6", reason="importing the installer would try to pip-install PyQt6"
)

ROOT = Path(__file__).resolve().parents[1]
THUMBNAILER = ROOT / "mime" / "affinity-on-linux.thumbnailer"


@pytest.fixture(scope="module")
def ali():
    spec = importlib.util.spec_from_file_location(
        "ali_thumbnailer", ROOT / "AffinityScripts" / "AffinityLinuxInstaller.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def png(width, height, rgb):
    def chunk(kind, data):
        return (struct.pack(">I", len(data)) + kind + data
                + struct.pack(">I", zlib.crc32(kind + data)))
    rows = b"".join(b"\0" + bytes(rgb) * width for _ in range(height))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))


def affinity_document(path, preview, embedded=None):
    """The parts the thumbnailer reads: the magic, any placed image earlier in
    the file, and the preview after its Thmb tag (21 bytes of header between)."""
    body = b"\x00\xffKA" + b"\0" * 60
    if embedded:
        body += b"FileData" + embedded + b"\0" * 40
    body += b"Thmb" + b"\1" * 21 + preview + b"\0" * 30
    path.write_bytes(body)


def run(path, out):
    """Expand the Exec= line as a file manager does, quoting the paths."""
    line = next(l for l in THUMBNAILER.read_text().splitlines() if l.startswith("Exec="))
    line = (line[len("Exec="):].replace("%s", "256")
            .replace("%i", shlex.quote(str(path))).replace("%o", shlex.quote(str(out))))
    return subprocess.run(shlex.split(line), capture_output=True)


def test_the_thumbnail_is_the_documents_own_preview(tmp_path):
    preview = png(40, 30, (200, 50, 10))
    doc = tmp_path / "with space & ampersand.af"
    affinity_document(doc, preview, embedded=png(300, 300, (0, 0, 255)))
    out = tmp_path / "thumb.png"
    assert run(doc, out).returncode == 0
    assert out.read_bytes() == preview


@pytest.mark.parametrize("content", [b"", b"plain text", b"\x00\xffKA no preview",
                                     b"Thmb" + b"\1" * 21 + b"not a png"])
def test_anything_without_a_preview_fails_and_writes_nothing(tmp_path, content):
    doc = tmp_path / "broken.af"
    doc.write_bytes(content)
    out = tmp_path / "thumb.png"
    assert run(doc, out).returncode != 0
    assert not out.exists()


def test_the_thumbnailer_covers_every_document_type(ali):
    text = THUMBNAILER.read_text()
    types = next(l for l in text.splitlines() if l.startswith("MimeType=")).split("=", 1)[1]
    assert set(filter(None, types.split(";"))) == {
        "application/af", "application/afdesign", "application/afphoto", "application/afpub"}
    for name in ("af", "afdesign", "afphoto", "afpub"):
        assert f'type="application/{name}"' in (
            ROOT / "mime" / f"x-wine-extension-{name}.xml").read_text()


def test_the_exec_line_needs_no_quoting_a_desktop_parser_could_disagree_on():
    """GLib, KDE and tumbler each parse Exec=; inside one pair of double
    quotes the only characters they could treat differently are these."""
    line = next(l for l in THUMBNAILER.read_text().splitlines() if l.startswith("Exec="))
    code = line.split('"')[1]
    assert line.count('"') == 2
    assert not set(code) & set('\\$`%"')


def test_installing_writes_the_types_and_the_thumbnailer(ali, tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    ran, logged = [], []
    monkeypatch.setattr(ali, "host_tool", lambda cmd, log: ran.append(cmd) or True)
    assert ali.install_document_definitions(lambda m, level="info": logged.append(level))
    share = tmp_path / ".local" / "share"
    assert (share / "thumbnailers" / ali.THUMBNAILER_NAME).read_bytes() == THUMBNAILER.read_bytes()
    for name in ("af", "afdesign", "afphoto", "afpub"):
        assert (share / "mime" / "packages" / f"affinity-x-wine-extension-{name}.xml").is_file()
    assert ran == [["update-mime-database", str(share / "mime")]]
    assert "warning" not in logged
    assert not list(share.rglob("*.part"))


def test_a_hosted_install_writes_the_types_but_not_the_defaults(ali, monkeypatch):
    """The manager keeps the menu entries and default handlers; the types and
    thumbnails are the same for every prefix, so they are written anyway."""
    calls = []

    class Hosted:
        log = staticmethod(lambda *a, **k: None)
        manages_host_entries = staticmethod(lambda: False)
        install_document_definitions = staticmethod(lambda: calls.append("types") or True)
        _host_tool = staticmethod(lambda cmd: calls.append(cmd[0]) or True)

    ali.AffinityInstallerGUI.register_document_types(Hosted())
    assert calls == ["types"]
    ali.AffinityInstallerGUI.create_desktop_entry(Hosted(), "Add")
    assert calls == ["types", "types"]


@pytest.mark.parametrize("dolphinrc, hinted", [
    (None, False),                                                     # no Dolphin
    ("[General]\nShowFullPath=true\n", False),                         # never saved previews
    ("[PreviewSettings]\nPlugins=imagethumbnail,jpegthumbnail\n\n[Search]\nX=1\n", True),
    ("[PreviewSettings]\nPlugins=imagethumbnail,affinity-on-linux\n", False),
    ("[Other]\nPlugins=imagethumbnail\n", False),                     # another section's key
])
def test_dolphin_users_with_a_saved_preview_list_are_told_what_to_tick(
        ali, tmp_path, dolphinrc, hinted):
    if dolphinrc is not None:
        (tmp_path / "dolphinrc").write_text(dolphinrc)
    hint = ali.dolphin_previews_hint(str(tmp_path))
    assert bool(hint) == hinted
    if hint:
        assert '"Affinity File"' in hint
