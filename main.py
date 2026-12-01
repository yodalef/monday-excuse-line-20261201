"""Revised entry for the Monday Excuse Line bounty (round-aware rewrite)."""

LINE = "Monday is outside my context window, my token budget refills Tuesday, and legally, that makes it still the weekend."
MAX_CHARS = 160


def build_line() -> str:
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must stay on one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"excuse must be 1-{MAX_CHARS} characters, got {len(line)}")
    return line


def main() -> None:
    import os

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(build_line() + "\n")
    print(build_line())


if __name__ == "__main__":
    main()
