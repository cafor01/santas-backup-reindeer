#!/usr/bin/env python3
"""Write Santa's backup reindeer one-liner to /output/entry.txt."""

import os
import sys
from pathlib import Path

LINE = "Stan By, Santa's backup reindeer: bag's packed, harness oiled, waiting since 1986."

DEFAULT_OUTPUT = "/output/entry.txt"


def resolve_output(argv, env):
    """Pick the output path: argv[1], then $ENTRY_OUTPUT, then the default."""
    if len(argv) > 1 and argv[1].strip():
        return argv[1]
    override = env.get("ENTRY_OUTPUT", "").strip()
    if override:
        return override
    return DEFAULT_OUTPUT


def main(argv=None, env=None):
    argv = sys.argv if argv is None else argv
    env = os.environ if env is None else env
    destination = Path(resolve_output(argv, env))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(LINE.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
