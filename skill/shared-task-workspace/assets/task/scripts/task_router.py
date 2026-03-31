from __future__ import annotations

import argparse


def yes_no(value: str) -> bool:
    normalized = value.strip().lower()
    if normalized not in {"yes", "no"}:
        raise argparse.ArgumentTypeError("Expected yes or no")
    return normalized == "yes"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Recommend whether a task should use rule/config, script, skill, or agent."
    )
    parser.add_argument("description")
    parser.add_argument("--config-only", type=yes_no, default=False)
    parser.add_argument("--repeatable", type=yes_no, default=False)
    parser.add_argument("--steps-fixed", type=yes_no, default=False)
    parser.add_argument("--needs-judgment", type=yes_no, default=False)
    parser.add_argument("--path-unclear", type=yes_no, default=False)
    return parser


def main() -> None:
    args = build_parser().parse_args()

    if args.config_only:
        mode = "rule/config"
        reason = "An existing rule or template is enough."
    elif args.path_unclear:
        mode = "agent"
        reason = "The target is known but the path still needs exploration."
    elif args.steps_fixed and args.repeatable and not args.needs_judgment:
        mode = "script"
        reason = "The task is deterministic and repeatable."
    elif args.needs_judgment:
        mode = "skill"
        reason = "The workflow is stable but still needs bounded judgment."
    elif args.steps_fixed:
        mode = "script"
        reason = "The execution path is already known."
    else:
        mode = "skill"
        reason = "The workflow is not fully fixed, but it does not need open-ended exploration."

    print(f"Task: {args.description}")
    print(f"Recommended mode: {mode}")
    print(f"Reason: {reason}")


if __name__ == "__main__":
    main()
