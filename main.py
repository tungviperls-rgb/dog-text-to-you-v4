"""Write the dog's text message to /output/entry.txt (one line, <=160 chars)."""

import os

TEXT = (
    "you spelled W-A-L-K so i wouldn't know. i know. "
    "i've known since tuesday. bring the blue leash, "
    "the red one makes me look fat."
)


def main() -> None:
    line = " ".join(TEXT.split())
    if not 1 <= len(line) <= 160 or len(line.encode("utf-8")) > 160:
        raise ValueError(f"entry line out of gate: {len(line)} chars")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
