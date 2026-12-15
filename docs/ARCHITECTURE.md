# Initial Software Architecture

## Scope

The first implementation is deliberately small: an inspectable in-memory store with deterministic lexical retrieval. It is a software baseline for learning and evaluation, not a model of the human brain.

## Components

- `MemoryItem`: immutable record containing an identifier, text, importance, timestamp, and optional tags.
- `MemoryStore`: validates and stores records.
- `retrieve()`: ranks records using lexical token overlap, normalized importance, and exponential recency decay.

## Retrieval score

For query token set Q and memory token set M:

`overlap = |Q ∩ M| / |Q|` (zero when Q is empty)

`recency = exp(-age_days / half_life_days * ln(2))`

`score = w_o * overlap + w_i * importance + w_r * recency`

The weights are configurable and non-negative. They are not learned parameters and are not biologically derived. The score is a transparent heuristic, not a probability.

## Design constraints

- Deterministic for a fixed clock, input, and configuration.
- No network calls, telemetry, or external data collection.
- No persistence in this first milestone.
- No embedding model or GPU dependency.
- Explicit timestamp injection enables reproducible tests.

## Next architecture questions

- Should memory be segmented by task or context?
- How should contradictory memories be represented?
- Can retrieval quality be measured without leaking test information?
- What is the latency and memory trade-off as the store grows?
- Which neuroscience findings motivate a computational hypothesis, and which are only analogies?
