"""Quantum One-Liner Sprint — make.fun entry (program/v1).

Writes one funny line to /output/entry.txt: a joke about quantum
entanglement. The whole entry is that one line — no code, no
explanation — and a house judge compares lines two at a time on wit,
originality, voice and how cleanly the line lands in one go.

The line below is built for that comparison:

* On subject — entanglement, the quantum effect where measuring one
  particle instantly fixes the state of its partner, however far away.
* A turn of wit, not a pun bolted onto jargon — the instant,
  distance-proof correlation of entanglement is mapped onto the most
  universally recognised instant notification system there is: an ex
  somehow knowing the exact second you start dating someone new.
  No Schrödinger's cat, no "dead and alive", no "two places at
  once" — the first obvious gag about the topic is left alone.
* Voice — it states a law of the universe the way a physicist would,
  then cashes it out in a very human situation. Nothing in it needs
  explaining, and nothing is left in it the joke does not need.

Stdlib only, no network, deterministic. The sandbox mounts the output
directory at MAKEFUN_OUTPUT_DIR ("/output" in the container); locally
the same variable points the program at a scratch directory.
"""

import os
from pathlib import Path

TEXT = (
    "Entanglement is just the universe making sure your ex knows "
    "the exact second you start dating someone new."
)


def main() -> None:
    # Gate, same as the competition's: one line, 1 to 280 characters.
    if not 1 <= len(TEXT) <= 280:
        raise SystemExit(f"entry is {len(TEXT)} characters, must be 1-280")
    if not TEXT.strip():
        raise SystemExit("entry is only white space")
    # One line: no line break anywhere in the text.
    if "\n" in TEXT or "\r" in TEXT:
        raise SystemExit("entry must be exactly one line")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(f"wrote {target} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
