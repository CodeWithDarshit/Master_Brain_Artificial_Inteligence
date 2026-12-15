from datetime import datetime, timedelta, timezone

import pytest

from master_brain_ai import MemoryItem, MemoryStore, RetrievalWeights


NOW = datetime(2026, 1, 1, tzinfo=timezone.utc)


def test_retrieval_prefers_matching_content():
    store = MemoryStore([
        MemoryItem("a", "neural memory consolidation", 0.5, NOW),
        MemoryItem("b", "quantum circuit simulation", 0.5, NOW),
    ])
    results = store.retrieve("neural memory", now=NOW)
    assert results[0][0].memory_id == "a"


def test_importance_and_recency_contribute_to_score():
    store = MemoryStore([
        MemoryItem("old", "unrelated note", 1.0, NOW - timedelta(days=90)),
        MemoryItem("new", "unrelated note", 0.1, NOW),
    ])
    weights = RetrievalWeights(overlap=0, importance=0.2, recency=0.8)
    results = store.retrieve("no matching terms", now=NOW, weights=weights)
    assert results[0][0].memory_id == "new"


def test_top_k_and_empty_query_are_supported():
    store = MemoryStore([MemoryItem("a", "first note"), MemoryItem("b", "second note")])
    assert len(store.retrieve("", top_k=1, now=NOW)) == 1
    assert store.retrieve("", top_k=0, now=NOW) == []


def test_duplicate_ids_are_rejected():
    store = MemoryStore([MemoryItem("a", "first")])
    with pytest.raises(ValueError, match="duplicate"):
        store.add(MemoryItem("a", "second"))


@pytest.mark.parametrize("kwargs", [
    {"top_k": -1},
    {"half_life_days": 0},
])
def test_invalid_retrieval_parameters_are_rejected(kwargs):
    store = MemoryStore([MemoryItem("a", "note")])
    with pytest.raises(ValueError):
        store.retrieve("note", now=NOW, **kwargs)


def test_naive_timestamps_are_rejected():
    with pytest.raises(ValueError, match="timezone-aware"):
        MemoryItem("a", "note", created_at=datetime(2026, 1, 1))
