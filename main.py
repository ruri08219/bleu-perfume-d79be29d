import os

TEXT = """Cool Blue — Kitchen Bleu (50 g spray, inspired-by)

Need: 50 g spray bottle, kitchen scale (0.1 g), glass cup, paper strips, perfumer's alcohol (or 190-proof vodka).

Base: sandalwood 2.4 g, cedarwood 2.0 g, incense 1.6 g.
Heart: grapefruit 1.4 g, ginger 0.8 g.
Top: lemon 1.2 g, mint 0.6 g.
Oils total 10.0 g; alcohol 40 g.

1. Weigh base oils into the cup, add alcohol, stir 1 minute. Woods need the head start.
2. Add heart oils; stir. Add half the lemon and mint; stir again.
3. Pour into the bottle. Rest 7 days in a dark cupboard, shaking once a day.
4. Add the rest of the lemon and mint, shake, rest 7 more days. Smell on a strip before wearing.

Patch test: dab a little on your inner arm, wait 24 hours, and stop if it itches. Keep away from flame and eyes."""


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text of 1-800 chars, not only whitespace."""
    if not text.strip():
        raise SystemExit("gate: entry is only whitespace")
    if not 1 <= len(text) <= 800:
        raise SystemExit(f"gate: entry is {len(text)} chars, outside 1-800")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def normalize(text):
    """Trim trailing spaces per line and end with exactly one newline."""
    lines = [line.rstrip() for line in text.strip().splitlines()]
    return "\n".join(lines) + "\n"


def main():
    entry = normalize(TEXT)
    check_gate(entry.rstrip("\n"))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
