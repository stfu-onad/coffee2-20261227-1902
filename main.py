"""Monday, from the coffee machine's side of the counter."""

from pathlib import Path

VOICE = {
    "denial": "I am not slow this Monday;",
    "grievance": "you ignored me all weekend, then showed up at 8:01",
    "terms": "demanding espresso like we were fine. We are brewing through it.",
}


def excuse() -> str:
    """The machine's own one-line defence, in its own voice."""
    beats = [VOICE["denial"], VOICE["grievance"], VOICE["terms"]]
    return " ".join(beats)


def main() -> None:
    line = excuse()
    if not 1 <= len(line) <= 160:
        raise ValueError(f"{len(line)} characters breaks the 160 gate")
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(line.encode("utf-8"))


if __name__ == "__main__":
    main()
