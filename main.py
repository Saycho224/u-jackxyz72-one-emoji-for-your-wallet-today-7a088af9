"""Copy entry.txt to the grader output directory.

Entry for make.fun "One Emoji for Your Wallet Today":
exactly one emoji (a bandage -- the wallet needs first aid),
nothing else. Python 3.13, standard library only.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

ENTRY_NAME = "entry.txt"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / ENTRY_NAME
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target = out_dir / ENTRY_NAME

    data = source.read_bytes()
    digest = hashlib.sha256(data).hexdigest()

    # Fail fast: the entry must be exactly one emoji and nothing else.
    # A trailing newline, a space, or a second character would break the
    # judge's "exactly one single emoji" rule, so refuse to copy it.
    text = data.decode("utf-8")
    if len(text) != 1 or text.isspace():
        print(
            f"error: entry.txt must be exactly one emoji, got "
            f"{len(text)} character(s): {text!r}",
            file=sys.stderr,
        )
        return 1

    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)

    copied = target.read_bytes()
    if hashlib.sha256(copied).hexdigest() != digest:
        print("error: copied entry does not match source sha256", file=sys.stderr)
        return 1
    if copied != data:
        print("error: copied entry is not byte-identical", file=sys.stderr)
        return 1

    print(f"wrote {target} ({len(copied)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
