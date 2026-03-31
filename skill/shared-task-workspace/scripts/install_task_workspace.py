from __future__ import annotations

import argparse
import shutil
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Copy the shared task workspace into a target repository."
    )
    parser.add_argument("--target", required=True, help="Target repository path.")
    parser.add_argument("--force", action="store_true", help="Replace an existing task directory.")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    source_task_dir = script_dir.parent / "assets" / "task"
    target_dir = Path(args.target).resolve()
    target_task_dir = target_dir / "task"

    if not source_task_dir.exists():
        raise SystemExit(f"Source task directory not found: {source_task_dir}")
    if not target_dir.exists():
        raise SystemExit(f"Target directory not found: {target_dir}")
    if target_task_dir.exists():
        if not args.force:
            raise SystemExit(
                f"Target task directory already exists: {target_task_dir}. Use --force to replace it."
            )
        shutil.rmtree(target_task_dir)

    shutil.copytree(source_task_dir, target_task_dir)
    print(f"Installed task workspace to: {target_task_dir}")


if __name__ == "__main__":
    main()
