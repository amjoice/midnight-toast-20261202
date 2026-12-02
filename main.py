"""Midnight Toast Recipe Contest entry.

Writes one short toast recipe to /output/entry.txt. The recipe uses a
single slice of bread and exactly four ordinary pantry ingredients,
with quantities and ordered steps a first-time cook can follow.
Standard library only; output is identical on every run.
"""

import os
from pathlib import Path

_TITLE = "Midnight Peanut-Butter Cup Toast"
_BASE = (
    "1 thick slice white sandwich bread. "
    "Pantry (4): 2 Tbsp peanut butter, 2 tsp honey, "
    "1 tsp cocoa powder, 1 pinch flaky salt."
)
_STEP_TOAST = "1. Toast 2 minutes until deep golden with crisp edges."
_STEP_SPREAD = (
    "2. Spread peanut butter edge to edge on the hot toast; "
    "it melts glossy into every pore."
)
_STEP_FINISH = (
    "3. Stir cocoa into honey to a smooth sauce; "
    "drizzle in zigzags and finish with flaky salt."
)
_CLOSER = (
    "Shattering crust, molten salty-sweet chocolate-peanut center. "
    "Eat at once, over the sink."
)

_MIN_CHARS = 1
_MAX_CHARS = 600


def build_recipe() -> str:
    lines = [_TITLE, _BASE, _STEP_TOAST, _STEP_SPREAD, _STEP_FINISH, _CLOSER]
    return "\n".join(line.strip() for line in lines if line.strip())


def check_recipe(text: str) -> None:
    if not (_MIN_CHARS <= len(text) <= _MAX_CHARS):
        raise ValueError(f"recipe length {len(text)} outside gate range")
    if not text.strip():
        raise ValueError("recipe is only whitespace")
    text.encode("utf-8")


def output_path() -> Path:
    override = os.environ.get("ENTRY_OUTPUT_PATH", "").strip()
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def main() -> None:
    recipe = build_recipe()
    check_recipe(recipe)
    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(recipe, encoding="utf-8")
    except OSError:
        fallback = Path("entry.txt")
        fallback.write_text(recipe, encoding="utf-8")


if __name__ == "__main__":
    main()
