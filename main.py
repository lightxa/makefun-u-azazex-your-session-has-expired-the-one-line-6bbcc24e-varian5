"""Write the one-line expired-session notice to /output/entry.txt."""

LINE = (
    "Your session has expired. We cannot confirm whether your "
    "$4,812.37 rent payment went through. Please log in again "
    "and guess: late fee, or double rent."
)


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 199:
        raise ValueError("entry must be 1 to 199 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main() -> None:
    from pathlib import Path

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(validate(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
