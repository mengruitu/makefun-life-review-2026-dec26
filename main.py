import os
from pathlib import Path


ENTRY = "★★☆☆☆ 2026: sturdy build, constant buffering, and a fridge I opened four times like it had released new content."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
