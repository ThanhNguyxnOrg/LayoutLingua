import pymupdf
import pytest

from layoutlingua import server


@pytest.fixture
def session_cache(tmp_path, monkeypatch):
    cache = tmp_path / "sessions"
    cache.mkdir()
    monkeypatch.setattr(server, "_get_session_cache_dir", lambda: cache)
    monkeypatch.setattr(server, "_get_candidate_cache_dirs", lambda: [cache])
    monkeypatch.setattr(server, "_SESSIONS", {})
    return cache


@pytest.fixture
def pdf_bytes():
    with pymupdf.open() as doc:
        doc.new_page()
        return doc.tobytes()


def test_recovery_ignores_pdfs_outside_session_cache(tmp_path, monkeypatch, session_cache, pdf_bytes):
    desktop = tmp_path / "Desktop"
    desktop.mkdir()
    (desktop / "desktop.pdf").write_bytes(pdf_bytes)
    (tmp_path / "working-directory.pdf").write_bytes(pdf_bytes)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(server, "get_user_known_folders", lambda: {"Desktop": str(desktop)})

    assert server._get_or_recover_session("desktop.pdf") is None
    assert server._get_or_recover_session("working-directory.pdf") is None


def test_recovery_reads_source_pdf_from_session_cache(session_cache, pdf_bytes):
    session_dir = session_cache / "cached-document"
    session_dir.mkdir()
    (session_dir / "source.pdf").write_bytes(pdf_bytes)

    session = server._get_or_recover_session("cached-document")

    assert session is not None
    assert session["source_pdf_bytes"] == pdf_bytes
    assert session["page_count"] == 1
