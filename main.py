LINE = "I can't work today — my weekend update installed successfully, and now I only run on Tuesdays."


def validated_line() -> str:
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"entry must be 1-160 characters, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    return line


def main() -> None:
    import os
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validated_line() + "\n")
    print(validated_line())


if __name__ == "__main__":
    main()
