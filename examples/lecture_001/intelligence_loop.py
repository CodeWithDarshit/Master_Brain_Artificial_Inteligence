"""Lecture 001: a tiny closed-loop goal-directed agent.

This is a rule-based teaching demonstration, not a learning algorithm,
brain simulation, or evidence of general intelligence.
"""


def run_agent(start: int, target: int, *, low: int = 0, high: int = 10,
              max_steps: int = 30) -> list[dict[str, int | str]]:
    """Move one cell at a time toward a directly observed target."""
    if low > high:
        raise ValueError("low must be <= high")
    if not low <= start <= high or not low <= target <= high:
        raise ValueError("start and target must be inside world bounds")
    if max_steps < 0:
        raise ValueError("max_steps must be non-negative")

    position = start
    trace: list[dict[str, int | str]] = []

    for step in range(max_steps + 1):
        observation = target  # Perfect sensor: deliberately simple assumption.
        if position == observation:
            trace.append({
                "step": step,
                "position": position,
                "observation": observation,
                "action": "STOP",
            })
            return trace

        action = "RIGHT" if observation > position else "LEFT"
        trace.append({
            "step": step,
            "position": position,
            "observation": observation,
            "action": action,
        })
        position += 1 if action == "RIGHT" else -1

    return trace


if __name__ == "__main__":
    for record in run_agent(start=2, target=8):
        print(record)
