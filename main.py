"""Write the umbrella's one-sentence excuse to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "Look, I held through three bus stops and your grocery run, "
    "but when you angled me into that sideways gust to shield "
    "your phone, my ribs filed for divorce."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200, "gate: 1-200 characters"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
