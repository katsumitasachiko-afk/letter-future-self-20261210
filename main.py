"""Write one letter to /output/entry.txt, or to MAKEFUN_OUTPUT_DIR."""

import os
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().with_name("sentence.txt")
    try:
        payload = source.read_bytes()
    except OSError as error:
        raise SystemExit(f"Cannot read {source}: {error}") from error

    # A final LF may terminate the source file without belonging to the letter.
    payload = payload.removesuffix(b"\n")
    try:
        letter = payload.decode("utf-8")
    except UnicodeDecodeError as error:
        raise SystemExit("Invalid sentence.txt: expected UTF-8 text.") from error

    if not 1 <= len(letter) <= 500:
        raise SystemExit(
            f"Invalid sentence.txt: expected 1–500 characters, got {len(letter)}."
        )
    if not letter.strip():
        raise SystemExit("Invalid sentence.txt: the letter cannot be only whitespace.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination = output_dir / "entry.txt"
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(payload)
        destination.chmod(0o644)
    except OSError as error:
        raise SystemExit(f"Cannot write {destination}: {error}") from error


if __name__ == "__main__":
    main()
