"""Announce Santa's backup reindeer for the make.fun naming gate.

The naming line lives in entry.txt beside this file. Before writing
it out, confirm the gate contract: UTF-8, a single line of 1 to 160
characters, and a line that still introduces a named understudy
reindeer rather than drifting into a generic Christmas greeting.
"""

from pathlib import Path

CHARACTER_CAP = 160
ENTRY_DIR = Path(__file__).resolve().parent
LINE_FILE = ENTRY_DIR / "entry.txt"
REQUIRED_WORDS = ("santa", "reindeer")
UNDERSTUDY_WORDS = ("backup", "understudy", "standby", "reserve")


def fetch_line() -> str:
    """Return the stripped contents of entry.txt as one line."""
    contents = LINE_FILE.read_bytes().decode("utf-8")
    candidate = contents.strip()
    if not candidate:
        raise ValueError("entry.txt is blank; the reindeer has no name")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("a naming line is one line, however proud the deer")
    return candidate


def check_line(line: str) -> None:
    """Raise unless the line fits the gate and keeps the naming angle."""
    if len(line) > CHARACTER_CAP:
        raise ValueError(f"line runs {len(line)} characters; cap is {CHARACTER_CAP}")
    if "  " in line:
        raise ValueError("double space found in the announcement")
    lowered = line.lower()
    missing = [word for word in REQUIRED_WORDS if word not in lowered]
    if missing:
        raise ValueError(f"line never mentions: {', '.join(missing)}")
    if not any(word in lowered for word in UNDERSTUDY_WORDS):
        raise ValueError("the understudy angle vanished from the line")
    if not line.endswith((".", "!", "?")):
        raise ValueError("the announcement should end with punctuation")
    if ":" not in line:
        raise ValueError("the announcement should introduce the name with a colon")
    intro_words = line.split(":", 1)[0].split()
    name_words = intro_words[1:] if intro_words and intro_words[0] == "Meet" else intro_words
    if not name_words or not all(word[0].isupper() for word in name_words):
        raise ValueError("each word of the reindeer's name should start with a capital letter")


def output_file() -> Path:
    """Use the sealed /output directory when present, else local output/."""
    sealed = Path("/output")
    if sealed.is_dir():
        return sealed / "entry.txt"
    fallback = ENTRY_DIR / "output"
    fallback.mkdir(exist_ok=True)
    return fallback / "entry.txt"


def main() -> None:
    line = fetch_line()
    check_line(line)
    target = output_file()
    target.write_text(line + "\n", encoding="utf-8")
    confirmed = target.read_text(encoding="utf-8").strip()
    if confirmed != line:
        raise RuntimeError("disk copy differs from the naming line")
    print(f"standby reindeer introduced in {len(line)} characters, saved to {target}")
    print(line)


if __name__ == "__main__":
    main()
