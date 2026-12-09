"""Windows MAX_PATH regression: deep project roots must still import bundles."""

import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pa_ases.util import read_file_bytes, sha256_bytes, sha256_file, write_file_bytes


@pytest.mark.skipif(os.name != "nt", reason="Windows MAX_PATH behaviour")
def test_write_read_and_hash_beyond_max_path(tmp_path):
    deep = tmp_path
    for index in range(20):
        deep = deep / f"level-{index:02d}-abcdefghij"
    target = deep / "payload.bin"
    assert len(str(target)) > 260

    data = b"pa-ases-long-path"
    write_file_bytes(target, data)

    assert read_file_bytes(target) == data
    assert sha256_file(target) == sha256_bytes(data)
