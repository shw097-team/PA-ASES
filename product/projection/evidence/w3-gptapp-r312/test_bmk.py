"""Tests for bmk.py (run with: python -m pytest -q)."""

import threading

import pytest

from bmk import BookmarkStore


@pytest.fixture()
def store(tmp_path):
    return BookmarkStore(tmp_path / "bookmarks.sqlite3")


def test_add_then_list(store):
    bookmark, created = store.add("https://example.com", "Example")
    assert created is True
    assert bookmark.url == "https://example.com"
    assert store.list() == [bookmark]


def test_same_url_is_stored_once(store):
    first, created_first = store.add("https://example.com", "Example")
    second, created_second = store.add("https://example.com", "Other title")
    assert created_first is True
    assert created_second is False
    assert first.id == second.id
    assert store.count() == 1
    assert store.list()[0].title == "Example"  # original row kept untouched


def test_different_urls_are_kept(store):
    store.add("https://a.example", "A")
    store.add("https://b.example", "B")
    assert [b.url for b in store.list()] == ["https://a.example", "https://b.example"]


def test_search_matches_url_and_title(store):
    store.add("https://python.org", "Python docs")
    store.add("https://example.com", "Example site")
    assert [b.title for b in store.search("python")] == ["Python docs"]
    assert [b.title for b in store.search("EXAMPLE")] == ["Example site"]
    assert store.search("no-such-bookmark") == []


def test_data_survives_reload(tmp_path):
    path = tmp_path / "bookmarks.sqlite3"
    BookmarkStore(path).add("https://example.com", "Example")
    reloaded = BookmarkStore(path)
    assert [b.url for b in reloaded.list()] == ["https://example.com"]


def test_empty_url_is_rejected(store):
    with pytest.raises(ValueError):
        store.add("   ", "no url")
    assert store.count() == 0


def test_eight_threads_adding_same_url_keep_one_row(store):
    url = "https://race.example"
    barrier = threading.Barrier(8)
    errors = []

    def worker(index):
        try:
            local_store = BookmarkStore(store.path)
            barrier.wait(timeout=10)
            local_store.add(url, f"title-{index}")
        except Exception as exc:  # pragma: no cover - surfaced below
            errors.append(exc)

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=30)

    assert not errors, errors
    assert all(not thread.is_alive() for thread in threads)
    assert store.count() == 1
    matches = store.search(url)
    assert len(matches) == 1
    assert matches[0].url == url
