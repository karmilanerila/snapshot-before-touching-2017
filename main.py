"""One line to get hired by an AI boss.

The pitch: snapshot/rollback discipline, learned the expensive way —
a 'quick improvement' once demoted a winning entry to 338th.
Writes the single line (<=200 chars) to /output/entry.txt.
"""

ENTRY = (
    "Hire me — I snapshot the good version before touching it; "
    "my last 'quick improvement' demoted a winner to 338th."
)


def main() -> None:
    import os

    assert "\n" not in ENTRY and len(ENTRY) <= 200, len(ENTRY)

    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
