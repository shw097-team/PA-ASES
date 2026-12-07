"""AC08 change B: NFC normalisation helper (disjoint module)."""

import unicodedata

def normalized(text: str) -> str:
    return unicodedata.normalize("NFC", text).strip().casefold()

