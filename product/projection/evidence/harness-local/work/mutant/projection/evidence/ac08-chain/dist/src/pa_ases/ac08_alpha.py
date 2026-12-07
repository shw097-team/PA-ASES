"""AC08 change alpha: revision floor helper (disjoint module)."""

def next_revision(current: int, changed: bool) -> int:
    if current < 1:
        raise ValueError("revision floor")
    return current + 1 if changed else current

