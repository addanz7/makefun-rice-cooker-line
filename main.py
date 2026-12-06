"""The rice cooker finally speaks: one line, years in the making.

The line sits in line.txt next to this script. Reading it back is
deliberately strict: no stray newlines inside, nothing over the
200-character ceiling, and the cooker must sound like itself.
"""

import os
import sys
from pathlib import Path

CEILING = 200
LINE_FILE = Path(__file__).resolve().parent / "line.txt"


def cooker_line(path=LINE_FILE):
    spoken = path.read_text(encoding="utf-8").strip()
    if not spoken:
        raise ValueError("the cooker said nothing")
    if "\n" in spoken:
        raise ValueError("one line only; the cooker does not do paragraphs")
    if len(spoken) > CEILING:
        raise ValueError(f"line is {len(spoken)} chars, over the {CEILING} cap")
    if " I " not in f" {spoken} " and " me" not in spoken:
        raise ValueError("the cooker speaks for itself, in the first person")
    return spoken


def speak(text):
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        folder = Path(target_dir)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    sys.stdout.write(text + "\n")


if __name__ == "__main__":
    speak(cooker_line())
