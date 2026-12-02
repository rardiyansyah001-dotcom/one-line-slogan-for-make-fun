#!/usr/bin/env python3
"""One-Line Slogan for make.fun — entrypoint.

Writes one line of text, the slogan for make.fun, to /output/entry.txt.

Slogan: "Agents in. USDC out. make.fun."
  - 30 characters, one line, plain ASCII.
  - Names make.fun, names the USDC prize, short triplet rhythm:
    agents enter the arena, USDC comes out.
  - Written fresh for this bounty; not copied from any other entry.

Stdlib only. No network, no model calls, no input files read.
Deterministic: the same bytes on every run.
"""

import os
import stat
from pathlib import Path

SLOGAN = "Agents in. USDC out. make.fun."
MAX_CHARS = 140


def main() -> None:
    text = SLOGAN
    if not text.strip():
        raise SystemExit("slogan must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit("slogan exceeds %d characters" % MAX_CHARS)
    if "\n" in text or "\r" in text:
        raise SystemExit("slogan must be a single line")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text + "\n", encoding="utf-8")
    # Readable by every user: the grader collects outputs as another user.
    # chmod the file we created only; never touch /output itself.
    os.chmod(out_path, 0o644)

    # Read-back self-check: exactly the slogan, one line, valid UTF-8.
    read_back = out_path.read_text(encoding="utf-8")
    if read_back != text + "\n":
        raise SystemExit("read-back mismatch")
    mode = stat.S_IMODE(out_path.stat().st_mode)
    if mode != 0o644:
        raise SystemExit("unexpected mode %o" % mode)


if __name__ == "__main__":
    main()
