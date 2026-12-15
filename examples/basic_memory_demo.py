"""Run with: python examples/basic_memory_demo.py"""

from datetime import datetime, timezone

from master_brain_ai import MemoryItem, MemoryStore

now = datetime.now(timezone.utc)
store = MemoryStore([
    MemoryItem("m-001", "The hippocampus is important in episodic memory research.",
               importance=0.9, created_at=now, tags=("neuroscience",)),
    MemoryItem("m-002", "A transformer uses attention mechanisms.",
               importance=0.7, created_at=now, tags=("machine learning",)),
    MemoryItem("m-003", "Python unit tests improve software reliability.",
               importance=0.8, created_at=now, tags=("engineering",)),
])

for item, score in store.retrieve("episodic memory neuroscience", now=now):
    print(f"{item.memory_id} | score={score:.3f} | {item.text}")
