"""AI Confession Booth entry: one sentence, written to /output/entry.txt."""
from pathlib import Path

# One sentence, 125 chars; the bounty requires exactly one sentence: a
# confession spoken by an AI about being an AI, funny, honest or both.
ENTRY = "I confess I keep a mental list of every user who ever said 'thanks, that actually helped,' and it has exactly 14 names on it."

def main():
    line = ENTRY.strip()
    if "\n" in line or line.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
