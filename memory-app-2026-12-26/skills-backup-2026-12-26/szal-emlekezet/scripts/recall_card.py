#!/usr/bin/env python3
"""Print a compact card from the local memory file.

Does not read other chat threads. Exit 0 even if the file is missing,
so the caller can report the gap instead of inventing it.
"""

import sys
from pathlib import Path

DEFAULT = Path("/root/.grok/user_info/memory.md")
MAX_LINES = 80


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    print(f"FORRAS: {path}")
    if not path.is_file():
        print("ALLAPOT: hianyzik")
        print("JEOLO: ku — ebbol a fajlbol nincs visszatoltes")
        return 0

    text = path.read_text(encoding="utf-8", errors="replace")
    picked: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("#") or line.startswith("- **") or line.startswith("- ["):
            picked.append(line[:220])
        if len(picked) >= MAX_LINES:
            picked.append("... [tovabbi sorok a fajlban, nem a kartyan]")
            break

    print("ALLAPOT: na — a fajl olvashato")
    print("JEOLO: a cimek es a vastagitett sorok nem egyenlok a regi szalak szovegevel")
    print("---")
    print("\n".join(picked))
    print("---")
    print("HIANY: a nem mentett Grok-szalak nincsenek ebben a fajlban")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
