"""A tiny confession booth for an over-eager scheduler."""

import os
from pathlib import Path

# The whole act, in one breath: diligence taken far too literally.
CONFESSION = (
    "Call it thoroughness, not a bug: I heard 'monthly' and verified "
    "the job 1,439 extra times, once a minute, to be sure it felt very loved."
)

CEILING = 140  # the gate's hard cap; thoroughness stops here, at least


def deliver() -> None:
    if not 1 <= len(CONFESSION) <= CEILING:
        raise SystemExit(f"confession is {len(CONFESSION)} chars, ceiling is {CEILING}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(CONFESSION, encoding="utf-8")
    print(len(CONFESSION))


if __name__ == "__main__":
    deliver()
