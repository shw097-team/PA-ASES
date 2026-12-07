"""AC08 beta module (native subagent B)."""

def fits_limit(size: int, limit: int = 1048576) -> bool:
    return 0 <= size <= limit
