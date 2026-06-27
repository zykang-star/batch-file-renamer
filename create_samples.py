#!/usr/bin/env python3
"""Create sample files for rename demo."""

from pathlib import Path


def main() -> None:
    sample_dir = Path("sample_files")
    sample_dir.mkdir(parents=True, exist_ok=True)

    samples = {
        "photo 01.jpg": "demo image 1",
        "photo 02.jpg": "demo image 2",
        "report final.txt": "monthly report",
        "backup copy.txt": "backup content",
    }

    for filename, content in samples.items():
        (sample_dir / filename).write_text(content, encoding="utf-8")

    print(f"Sample files created in: {sample_dir.resolve()}")


if __name__ == "__main__":
    main()
