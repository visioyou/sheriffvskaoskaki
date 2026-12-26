#!/usr/bin/env python3
import os
import shutil
import tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
src = here / "entry.png"
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out_dir.mkdir(parents=True, exist_ok=True)
dst = out_dir / "entry.png"

size = src.stat().st_size
if size > 1048576:
    raise SystemExit(f"entry.png kegedean: {size} byte, max 1048576")

# tulis ke temp dulu biar nggak ada file setengah jadi
fd, tmp = tempfile.mkstemp(dir=str(out_dir), suffix=".tmp")
try:
    with os.fdopen(fd, "wb") as f, open(src, "rb") as s:
        shutil.copyfileobj(s, f)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(tmp, 0o644)
    os.replace(tmp, dst)
except BaseException:
    try:
        os.unlink(tmp)
    except OSError:
        pass
    raise
