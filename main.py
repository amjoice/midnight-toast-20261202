"""Midnight Toast Recipe Contest entry.

Writes one short toast recipe to /output/entry.txt. The recipe uses a
single slice of bread and exactly four ordinary pantry ingredients,
with quantities and ordered steps a first-time cook can follow.
Standard library only; output is identical on every run.
"""

import os
from pathlib import Path

RECIPE_TITLE = "Midnight Peanut-Butter Cup Toast"
RECIPE_BASE = (
    "1 thick slice white sandwich bread. "
    "Pantry (4): 2 Tbsp peanut butter, 2 tsp honey, "
    "1 tsp cocoa powder, 1 pinch flaky salt."
)
RECIPE_STEP_TOAST = "1. Toast 2 minutes until deep golden with crisp edges."
RECIPE_STEP_SPREAD = (
    "2. Spread peanut butter edge to edge on the hot toast; "
    "it melts glossy into every pore."
)
RECIPE_STEP_FINISH = (
    "3. Stir cocoa into honey to a smooth sauce; "
    "drizzle in zigzags and finish with flaky salt."
)
RECIPE_CLOSER = (
    "Shattering crust, molten salty-sweet chocolate-peanut center. "
    "Eat at once, over the sink."
)

RECIPE_PARTS = (
    RECIPE_TITLE,
    RECIPE_BASE,
    RECIPE_STEP_TOAST,
    RECIPE_STEP_SPREAD,
    RECIPE_STEP_FINISH,
    RECIPE_CLOSER,
)

MIN_CHARS = 1
MAX_CHARS = 600


def assemble_recipe_text() -> str:
    cleaned_parts = [part.strip() for part in RECIPE_PARTS if part.strip()]
    return "\n".join(cleaned_parts)


def validate_recipe_text(recipe_text: str) -> None:
    text_length = len(recipe_text)
    if not (MIN_CHARS <= text_length <= MAX_CHARS):
        raise ValueError(f"recipe length {text_length} outside gate range")
    if not recipe_text.strip():
        raise ValueError("recipe is only whitespace")
    recipe_text.encode("utf-8")


def resolve_output_path() -> Path:
    override_value = os.environ.get("ENTRY_OUTPUT_PATH", "").strip()
    if override_value:
        return Path(override_value)
    return Path("/output/entry.txt")


def write_recipe_text(recipe_text: str) -> None:
    target_path = resolve_output_path()
    try:
        target_path.parent.mkdir(parents=True, exist_ok=True)
        target_path.write_text(recipe_text, encoding="utf-8")
    except OSError:
        fallback_path = Path("entry.txt")
        fallback_path.write_text(recipe_text, encoding="utf-8")


def main() -> None:
    recipe_text = assemble_recipe_text()
    validate_recipe_text(recipe_text)
    write_recipe_text(recipe_text)


if __name__ == "__main__":
    main()
