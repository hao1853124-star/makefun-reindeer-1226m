"""Introduce Santa's understudy reindeer, exactly as written.

The introduction lives in ``entry.txt`` next to this script. This
module validates that line against the contest rules -- one line,
within the character budget, clearly naming a stand-in reindeer --
and then copies it to the output location unchanged.
"""

from pathlib import Path

CHAR_BUDGET = 160
HERE = Path(__file__).resolve().parent
TEXT_PATH = HERE / "entry.txt"

MUST_MENTION = ("santa", "reindeer")
# One of these marks the deer as the understudy rather than a regular.
STAND_IN_TERMS = ("backup", "understudy", "standby", "reserve")
SENTENCE_ENDINGS = (".", "!", "?")


def load_introduction() -> str:
    """Read ``entry.txt`` as UTF-8 and return its single trimmed line."""
    raw = TEXT_PATH.read_bytes().decode("utf-8")
    intro = raw.strip()
    if not intro:
        raise ValueError("entry.txt is blank; nobody got introduced")
    if "\n" in intro or "\r" in intro:
        raise ValueError("the introduction must fit on one line")
    return intro


def check_format(intro: str) -> None:
    """Apply the mechanical rules: budget, spacing, final punctuation."""
    if len(intro) > CHAR_BUDGET:
        raise ValueError(
            f"introduction runs {len(intro)} chars, budget is {CHAR_BUDGET}"
        )
    if "  " in intro:
        raise ValueError("double space spotted; use single spaces throughout")
    if not intro.endswith(SENTENCE_ENDINGS):
        raise ValueError("end the introduction with '.', '!' or '?'")


def check_cast(intro: str) -> None:
    """Confirm Santa, a reindeer, and the stand-in angle all appear."""
    lowered = intro.lower()
    absent = [term for term in MUST_MENTION if term not in lowered]
    if absent:
        raise ValueError("missing required mention(s): " + ", ".join(absent))
    if not any(term in lowered for term in STAND_IN_TERMS):
        raise ValueError(
            "nothing marks this deer as a stand-in; try one of: "
            + ", ".join(STAND_IN_TERMS)
        )


def check_name(intro: str) -> None:
    """The part before the colon names the deer, word by capitalised word."""
    if ":" not in intro:
        raise ValueError("put a colon after the name, e.g. 'Meet Plan Bambi: ...'")
    heading = intro.split(":", 1)[0].split()
    # A leading 'Meet' is the greeting, not part of the name itself.
    name_parts = heading[1:] if heading and heading[0] == "Meet" else heading
    if not name_parts:
        raise ValueError("no name before the colon; who is being introduced?")
    lowercase_parts = [part for part in name_parts if not part[0].isupper()]
    if lowercase_parts:
        raise ValueError(
            "capitalise every word of the name; fix: "
            + ", ".join(lowercase_parts)
        )


def pick_output() -> Path:
    """Write to the sealed ``/output`` mount when present, else locally."""
    sealed = Path("/output")
    if sealed.is_dir():
        return sealed / "entry.txt"
    folder = HERE / "output"
    folder.mkdir(exist_ok=True)
    return folder / "entry.txt"


def publish(intro: str, target: Path) -> None:
    """Write the line plus a newline, then read it back to confirm."""
    target.write_text(intro + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8").strip() != intro:
        raise RuntimeError(f"read-back from {target} differs from the input")


def main() -> None:
    intro = load_introduction()
    check_format(intro)
    check_cast(intro)
    check_name(intro)
    target = pick_output()
    publish(intro, target)
    heading = intro.split(":", 1)[0]
    print(f"ok: {heading} ({len(intro)} chars) -> {target}")
    print(intro)


if __name__ == "__main__":
    main()
