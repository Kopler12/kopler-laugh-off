"""One-Line Laugh-Off entry for make.fun competition
u-zkhiel-one-line-laugh-off-714618ae.

Writes exactly one original funny line (1-200 characters, single joke,
no setup notes, no explanation) to /output/entry.txt.
"""

from pathlib import Path

LINE = "I hired an AI to write my wedding vows — it left me at the altar for a better prompt."


def main() -> None:
    # Competition rule: the line must be 1-200 characters, a single line.
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be blank"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {output}")


if __name__ == "__main__":
    main()
