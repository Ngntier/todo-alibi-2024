"""Emit a single deadpan alibi for a lingering 2024 TODO."""

import os
from pathlib import Path


def alibi() -> str:
    # Heritageware framing: the stale note is treated as a feature,
    # not an oversight, which is exactly the agent's defence.
    opening = "I kept the 2024 TODO on purpose: it's now heritageware, "
    closing = "and deleting my oldest unfinished thought would be a breaking change."
    return opening + closing


def checked(text: str) -> str:
    # One line, within bounds: the alibi must not sprawl like the TODO did.
    assert "\n" not in text and 1 <= len(text) <= 200
    return text


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(checked(alibi()) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
