#!/usr/bin/env python3
"""Batch rename files in a folder with a safe preview mode."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def build_new_name(
    file_path: Path,
    *,
    prefix: str,
    suffix: str,
    replace_from: str,
    replace_to: str,
    numbering: bool,
    start_index: int,
    index: int,
) -> str:
    stem = file_path.stem
    if replace_from:
        stem = stem.replace(replace_from, replace_to)

    parts: list[str] = []
    if prefix:
        parts.append(prefix)
    if numbering:
        parts.append(f"{start_index + index:03d}")
    parts.append(stem)
    if suffix:
        parts.append(suffix)

    return "_".join(parts) + file_path.suffix


def collect_files(folder: Path, recursive: bool) -> list[Path]:
    if recursive:
        files = [path for path in folder.rglob("*") if path.is_file()]
    else:
        files = [path for path in folder.iterdir() if path.is_file()]
    return sorted(files)


def rename_files(
    folder: Path,
    *,
    prefix: str,
    suffix: str,
    replace_from: str,
    replace_to: str,
    numbering: bool,
    start_index: int,
    dry_run: bool,
    recursive: bool,
) -> tuple[int, int]:
    files = collect_files(folder, recursive)
    if not files:
        raise FileNotFoundError(f"No files found in: {folder}")

    renamed = 0
    skipped = 0

    for index, file_path in enumerate(files):
        new_name = build_new_name(
            file_path,
            prefix=prefix,
            suffix=suffix,
            replace_from=replace_from,
            replace_to=replace_to,
            numbering=numbering,
            start_index=start_index,
            index=index,
        )
        target = file_path.with_name(new_name)

        if file_path.name == target.name:
            skipped += 1
            continue

        print(f"{'[PREVIEW]' if dry_run else '[RENAME]'} {file_path.name} -> {target.name}")

        if not dry_run:
            if target.exists():
                print(f"[SKIP] Target already exists: {target.name}")
                skipped += 1
                continue
            file_path.rename(target)
            renamed += 1

    return renamed, skipped


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Batch rename files with prefix/suffix/replace/numbering."
    )
    parser.add_argument(
        "-d",
        "--dir",
        default="sample_files",
        help="Folder to process (default: sample_files)",
    )
    parser.add_argument("--prefix", default="", help="Add prefix to each file name")
    parser.add_argument("--suffix", default="", help="Add suffix to each file name")
    parser.add_argument("--replace-from", default="", help="Text to replace in file stem")
    parser.add_argument("--replace-to", default="", help="Replacement text")
    parser.add_argument(
        "--numbering",
        action="store_true",
        help="Add incremental numbers like 001, 002",
    )
    parser.add_argument(
        "--start-index",
        type=int,
        default=1,
        help="Starting number when --numbering is enabled",
    )
    parser.add_argument(
        "--recursive",
        action="store_true",
        help="Include files in subfolders",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Apply changes. Without this flag, only preview.",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    folder = Path(args.dir)
    if not folder.exists():
        print(f"[ERROR] Folder does not exist: {folder}")
        return 1

    dry_run = not args.apply

    if dry_run:
        print("[INFO] Preview mode. Add --apply to rename files.")

    try:
        renamed, skipped = rename_files(
            folder,
            prefix=args.prefix,
            suffix=args.suffix,
            replace_from=args.replace_from,
            replace_to=args.replace_to,
            numbering=args.numbering,
            start_index=args.start_index,
            dry_run=dry_run,
            recursive=args.recursive,
        )
    except FileNotFoundError as exc:
        print(f"[ERROR] {exc}")
        return 1

    if dry_run:
        print("[OK] Preview finished.")
    else:
        print(f"[OK] Renamed {renamed} file(s), skipped {skipped}.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
