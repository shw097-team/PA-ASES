"""AC08 change A: display name guard (disjoint module)."""

def guard_display_name(name: str) -> str:
    if not name or any(ch in name for ch in ("/", "\\")):
        raise ValueError("bad name")
    return name.strip()

