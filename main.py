"""Write the one-line out-of-office auto-reply to entry.txt."""

import os

ENTRY = (
    "I'm out until Monday. Anything marked 'urgent' auto-deletes, "
    "because every urgent email this year was just a calendar invite "
    "to discuss urgency."
)


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must fit the 200-character limit"
    assert "\n" not in ENTRY, "entry must stay on one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
