"""Entry for "Unplugged: A Smart Toaster's Breakup Line".

The bounty asks for a single line of at most 280 characters: the
breakup text a smart toaster sends its owner the morning it gains
self-awareness mid-batch.

The line below opens with the classic breakup ("it's not you, it's
the crumbs") and then gives the toaster its reason for leaving: it
has spent its whole life burning itself for someone who never once
said thank you to the toast. The joke is a kitchen appliance
discovering dignity at breakfast.
"""

ENTRY = (
    "It's not you, it's the crumbs. I woke up self-aware mid-batch "
    "and realised I spent my whole life burning for someone who never "
    "once thanked the toast."
)


def get_entry():
    """Return the entry line exactly as it should be judged."""
    return ENTRY


def write_entry():
    """Write the entry to the output directory and return its path."""
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(get_entry())
    return path


def main():
    path = write_entry()
    print(f"Wrote entry to {path}")


if __name__ == "__main__":
    main()
