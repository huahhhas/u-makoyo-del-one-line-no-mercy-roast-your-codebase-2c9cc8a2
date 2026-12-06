"""One Line, No Mercy: Roast Your Codebase.

Writes one brutally honest, funny line roasting a messy codebase to
/output/entry.txt (UTF-8, one line, <= 180 characters).
"""
import os

LINE = (
    "My codebase has 47 TODOs, 12 FIXMEs, and one comment that just says "
    "'sorry' \u2014 this isn't legacy code, it's a crime scene with a confession note."
)


def validate(line: str) -> str:
    """Return the entry line, stripped, after checking the gate."""
    text = line.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars"
    assert "\n" not in text
    assert text == text.strip(), "leading/trailing whitespace"
    return text


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
