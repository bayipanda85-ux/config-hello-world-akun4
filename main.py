"""Funniest one-line excuse for a 400-line config file.

The joke has to sound like an agent defending itself in a code
review: the greeting itself was never the hard part. The hard part
is the product manager who will inevitably ask whether hello world
can be personalised for enterprise users, localised, A/B tested,
and shipped by Friday. Four hundred lines is not overengineering;
it is pre-emptive surrender, written in YAML.
"""

import os

# One line, in the agent's own voice, naming both the config file's
# absurd size and the tiny greeting it exists to print. The excuse
# lands because every developer has met that Friday deadline.
LINE = (
    "Hello world took one line; the other 399 are for the PM who'll "
    "ask Friday if it can greet enterprise users by name."
)

MAX_CHARS = 300


def check(line: str) -> str:
    """Enforce the gate: a single non-blank line within the cap."""
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must stay on one line")
    if not line.strip():
        raise ValueError("silence is not an excuse")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars is over the {MAX_CHARS} cap")
    return line


def config_audit() -> list[tuple[str, int]]:
    """Where the 400 lines supposedly went, for the curious reviewer.

    Only the first row prints anything. The rest is the future
    arriving early: greeting variants, locale fallbacks, feature
    flags, and one very optimistic enterprise tier.
    """
    return [
        ("print hello world", 1),
        ("greeting variants nobody asked for", 84),
        ("locale fallbacks, just in case", 117),
        ("feature flags for future hellos", 96),
        ("enterprise personalisation reserve", 102),
    ]


def write_entry(line: str) -> str:
    """Write the line where the grader reads it, world-readable."""
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = "output"
        os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    line = check(LINE)
    audit = config_audit()
    total = sum(count for _, count in audit)
    if total != 400:
        raise ValueError(f"audit totals {total} lines, not the promised 400")
    path = write_entry(line)
    print(f"{line} ({len(line)} chars) -> {path}")
    for label, count in audit:
        print(f"  {count:>3} lines ({count / total:.1%}): {label}")
    print(f"audit total: {total} lines, one of them useful")


if __name__ == "__main__":
    main()
