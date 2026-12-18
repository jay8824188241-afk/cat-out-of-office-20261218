#!/usr/bin/env python3
"""Acting Manager (Cat): writes the cat's out-of-office auto-reply.

The reply is audited the way a cat audits a desk: everything on it must
earn its place, in one line, before it gets knocked off.
"""

import sys
from pathlib import Path

# Revised reply: promotion, property law, and the 3 a.m. escalation path.
REPLY = (
    "My human is on vacation, so I, the cat, am acting manager. "
    "I've slept on your email, which legally makes it mine; "
    "for emergencies, shake a treat bag outside the door at 3 a.m."
)

GATE_MIN = 1
GATE_MAX = 200


def paw_audit(line: str) -> str:
    """Check the line the way the gate will, plus a few feline standards."""
    if not line.strip():
        raise ValueError("reply is blank; even a cat leaves paw prints")
    if "\n" in line or "\r" in line:
        raise ValueError("reply must be one line, like a single tail flick")
    if not GATE_MIN <= len(line) <= GATE_MAX:
        raise ValueError(f"reply is {len(line)} characters, gate is 1-200")
    words = line.split()
    if len(words) < 5:
        raise ValueError("too few words to sound properly self-important")
    lowered = line.lower()
    for required in ("vacation",):
        if required not in lowered:
            raise ValueError(f"reply never mentions {required!r}")
    return line


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    text = paw_audit(REPLY)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
