"""Drop It Like It's Prod — one-line excuse after dropping the production database."""

import os

LINE = (
    "Per my last message, the migration completed with zero errors: "
    "zero rows, zero tables, zero errors. Restore is at 4%."
)


def main() -> None:
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-empty line"
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
