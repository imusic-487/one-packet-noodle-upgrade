"""One Packet, One Genius Upgrade.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.

Pure standard library, deterministic, no network access.
"""

import os
import sys

# The entry: one sentence, one upgrade (crispy garlic chips).
ENTRY = (
    "Fry paper-thin garlic until golden and crackling, then scatter it "
    "over the noodles so it sizzles, snaps, and perfumes the steam with "
    "a nutty, toasted bite."
)

MAX_CHARS = 180


def gate(text):
    """Return an error message if the text fails the gate, else None."""
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if len(text) != len(text.strip()):
        return "entry has leading or trailing whitespace"
    if len(text) > MAX_CHARS:
        return "entry is %d characters, over the 180 limit" % len(text)
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if "  " in text:
        return "entry contains a double space"
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1:
        return "entry must be exactly one sentence (found %d terminators)" % terminators
    if not text.endswith("."):
        return "entry must end with a single full stop"
    return None


def main():
    error = gate(ENTRY)
    if error is not None:
        sys.stderr.write("gate failed: %s\n" % error)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if out_dir:
        candidates.append(os.path.join(out_dir, "output", "entry.txt"))
    candidates.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
    )
    last_error = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(ENTRY)
            return 0
        except OSError as exc:
            last_error = exc
    sys.stderr.write("could not write entry: %s\n" % last_error)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
