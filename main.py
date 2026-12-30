"""A bus speaks for itself about the morning it rolled past a waiting rider.

The single sentence stored below is told in the vehicle's own voice.
It is not the passenger explaining why they arrived late, and it is not
a driver filing a report either; the machine that did the passing is
the one doing the apologising, which is what gives the excuse its tilt.

The whole piece turns on the verb "waved". For the bus, a raised hand
seen in the mirror belonged to the language of greeting, the friendly
exchange it had answered the same way for hundreds of mornings. For the
person at the kerb, that identical gesture belonged to a completely
different language: it was a request to stop. One motion carried two
meanings, and the meanings were not mirror images of each other. A
hello can be returned at leisure, but a stop signal only works in the
few seconds before the vehicle is already gone, so the misunderstanding
cost the rider far more than it cost the bus. That uneven hinge, a
greeting on one side and a deadline on the other, is where the sentence
bends.
"""

from pathlib import Path

ENTRY = (
    "For 214 mornings on the 7:42 I waved back at you in my mirror, "
    "because a wave means hello where I was built; yours meant stop, "
    "and a bus six minutes down does not brake for a translation."
)

DESTINATION = Path("/output/entry.txt")
CHARACTER_LIMIT = 280


def inspect_entry(text: str) -> dict:
    """Break *text* down into the individual checks it must survive.

    Rather than collapsing everything into a single yes or no, each
    property is reported under its own key so a failure can be pointed
    at precisely: exactly one sentence-ending full stop and no other
    full stop earlier in the line, no stray line breaks that would
    smuggle in a second line, a length within the agreed character
    ceiling, and characters that all survive being encoded as UTF-8.
    """
    try:
        text.encode("utf-8")
        utf8_ok = True
    except UnicodeEncodeError:
        utf8_ok = False
    return {
        "single_full_stop": text.endswith(".") and text.count(".") == 1,
        "no_line_breaks": "\n" not in text and "\r" not in text,
        "within_limit": len(text) <= CHARACTER_LIMIT,
        "utf8_encodable": utf8_ok,
        "character_count": len(text),
    }


def entry_passes_basic_checks(text: str) -> bool:
    """Return True when every item in the inspection report passes."""
    report = inspect_entry(text)
    return all(
        report[key]
        for key in (
            "single_full_stop",
            "no_line_breaks",
            "within_limit",
            "utf8_encodable",
        )
    )


def publish_entry() -> None:
    """Print ENTRY and mirror it into the output file."""
    if not entry_passes_basic_checks(ENTRY):
        raise SystemExit("ENTRY failed its basic checks; refusing to publish.")
    print(ENTRY)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY + "\n", encoding="utf-8")


def show_check_report() -> int:
    """Print the inspection report for ENTRY without publishing it."""
    report = inspect_entry(ENTRY)
    for key, value in report.items():
        print(f"{key}: {value}")
    return 0 if entry_passes_basic_checks(ENTRY) else 1


if __name__ == "__main__":
    import sys

    if "--check" in sys.argv[1:]:
        raise SystemExit(show_check_report())
    publish_entry()
