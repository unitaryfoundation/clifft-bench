"""Move an 8-byte alignment NOP across the inner packed byte loop in disposable wheel copies."""

import hashlib
import shutil
from pathlib import Path

root = Path(__file__).parent
for row in (root / "extension-hashes.txt").read_text().splitlines()[:2]:
    name, location, original, shifted = row.split()
    offset = int(location, 16)
    dest = root / (name + "-shift8")
    shutil.copytree(Path(".campaign-envs") / name, dest, symlinks=True)
    so = next(dest.glob("lib/python*/site-packages/clifft/_clifft_core.abi3.so"))
    if not so.resolve().is_relative_to(dest.resolve()):
        raise ValueError("extension must be a disposable copy")
    data = so.read_bytes()
    if hashlib.sha256(data).hexdigest() != original:
        raise ValueError(f"unexpected {name} binary")
    nop = bytes.fromhex("0f 1f 84 00 00 00 00 00")
    loop = bytes.fromhex("49 89 f9 49 d3 e9 46 88 0c 06 49 ff c0 48 83 c1 08 4c 39 c3 75 ea")
    assert data[offset - 8 : offset + len(loop)] == nop + loop
    moved = data[: offset - 8] + loop + nop + data[offset + len(loop) :]
    if hashlib.sha256(moved).hexdigest() != shifted:
        raise ValueError(f"unexpected {name} result")
    so.write_bytes(moved)
    print(name, hex(offset), hashlib.sha256(data).hexdigest(), hashlib.sha256(moved).hexdigest())
