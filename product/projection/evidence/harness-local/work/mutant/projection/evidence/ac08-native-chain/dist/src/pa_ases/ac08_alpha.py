"""AC08 alpha module (native subagent A)."""

def clamp_revision(current: int, delta: int) -> int:
    if delta < 0:
        raise ValueError("delta must be non-negative")
    return current + delta
