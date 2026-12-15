"""A deterministic lexical memory-retrieval baseline.

This module is an engineering demonstration, not a biologically validated
model of human memory. The scoring terms are transparent heuristics.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import math
import re
from typing import Iterable


def _tokens(text: str) -> set[str]:
    """Return lowercase alphanumeric tokens from text."""
    return set(re.findall(r"[a-z0-9]+", text.lower()))


@dataclass(frozen=True, slots=True)
class MemoryItem:
    """One immutable memory record."""

    memory_id: str
    text: str
    importance: float = 0.5
    created_at: datetime | None = None
    tags: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.memory_id.strip():
            raise ValueError("memory_id must not be empty")
        if not self.text.strip():
            raise ValueError("text must not be empty")
        if not 0.0 <= self.importance <= 1.0:
            raise ValueError("importance must be between 0 and 1")
        if self.created_at is not None and self.created_at.tzinfo is None:
            raise ValueError("created_at must be timezone-aware")


@dataclass(frozen=True, slots=True)
class RetrievalWeights:
    """Non-negative weights for transparent heuristic scoring."""

    overlap: float = 0.65
    importance: float = 0.20
    recency: float = 0.15

    def __post_init__(self) -> None:
        if min(self.overlap, self.importance, self.recency) < 0:
            raise ValueError("weights must be non-negative")
        if self.overlap + self.importance + self.recency == 0:
            raise ValueError("at least one weight must be positive")


class MemoryStore:
    """In-memory collection with deterministic lexical retrieval."""

    def __init__(self, items: Iterable[MemoryItem] = ()) -> None:
        self._items: dict[str, MemoryItem] = {}
        for item in items:
            self.add(item)

    def add(self, item: MemoryItem) -> None:
        """Add a record; duplicate identifiers are rejected."""
        if item.memory_id in self._items:
            raise ValueError(f"duplicate memory_id: {item.memory_id}")
        self._items[item.memory_id] = item

    def __len__(self) -> int:
        return len(self._items)

    def retrieve(
        self,
        query: str,
        *,
        top_k: int = 5,
        now: datetime | None = None,
        half_life_days: float = 30.0,
        weights: RetrievalWeights | None = None,
    ) -> list[tuple[MemoryItem, float]]:
        """Rank memories by lexical overlap, importance, and recency.

        Returns (item, score) pairs in descending score order. Ties are
        resolved by memory_id for reproducibility.
        """
        if top_k < 0:
            raise ValueError("top_k must be non-negative")
        if half_life_days <= 0:
            raise ValueError("half_life_days must be positive")
        current = now or datetime.now(timezone.utc)
        if current.tzinfo is None:
            raise ValueError("now must be timezone-aware")
        weights = weights or RetrievalWeights()
        query_tokens = _tokens(query)
        total_weight = weights.overlap + weights.importance + weights.recency
        results: list[tuple[MemoryItem, float]] = []

        for item in self._items.values():
            item_tokens = _tokens(item.text + " " + " ".join(item.tags))
            overlap = (
                len(query_tokens & item_tokens) / len(query_tokens)
                if query_tokens else 0.0
            )
            created = item.created_at or current
            age_seconds = max(0.0, (current - created).total_seconds())
            age_days = age_seconds / 86400.0
            recency = math.exp(-math.log(2) * age_days / half_life_days)
            score = (
                weights.overlap * overlap
                + weights.importance * item.importance
                + weights.recency * recency
            ) / total_weight
            results.append((item, score))

        results.sort(key=lambda pair: (-pair[1], pair[0].memory_id))
        return results[:top_k]
