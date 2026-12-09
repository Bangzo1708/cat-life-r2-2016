"""Write the cat's one-line review of its human's life choices."""

import os
from pathlib import Path


def build_review() -> str:
    rating = "2 stars"
    ledger = [
        "9 years",
        "3 bosses",
        "2 exes",
        "1,147 nights past 2 a.m.",
        "savings $83→$41",
    ]
    mercy = "he still warms my spot before sitting"
    verdict = "Broke, but correctly house-trained"
    return f"{rating}: {', '.join(ledger)}; {mercy}. {verdict}."


def main() -> None:
    review = build_review()
    if not 1 <= len(review) <= 199 or "\n" in review:
        raise ValueError("review must be one line of 1 to 199 characters")

    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(review + "\n", encoding="utf-8")
    output.chmod(0o644)


if __name__ == "__main__":
    main()
