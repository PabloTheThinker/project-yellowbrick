#!/usr/bin/env python3
"""Project Yellowbrick local CLI."""

from __future__ import annotations

import argparse
import sys
import webbrowser
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))

import yellowbrick_core as core  # noqa: E402


def cmd_init(args: argparse.Namespace) -> int:
    results = core.init_project(args.path, force=args.force)
    target = core.project_path(args.path)
    print(f"Initializing Project Yellowbrick in {target}")
    for filename, status in results.items():
        print(f"{status:11} {filename}")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    status = core.project_status(args.path)
    print(f"Project Yellowbrick status for {status['path']}")
    for filename, file_status in status["files"].items():
        print(f"{file_status:11} {filename}")
    if status["missing"]:
        print("\nMissing files can be created with `yellowbrick init`.")
        return 1
    print("\nAll required Yellowbrick files are present.")
    return 0


def cmd_learn(args: argparse.Namespace) -> int:
    destination = core.add_learning_entry(
        args.path,
        args.title,
        entry_date=args.date,
        changed=args.changed,
        why=args.why,
        files=core.split_items(args.file),
        concept=args.concept,
        impact=args.impact,
        risks=args.risks,
        verify=args.verify,
    )
    print(f"Added learning entry: {args.title}")
    print(f"Updated: {destination}")
    return 0


def cmd_explain_code(args: argparse.Namespace) -> int:
    destination = core.add_code_explanation_entry(
        args.path,
        args.title,
        args.code_area,
        entry_date=args.date,
        does=args.does,
        works=args.works,
        important_parts=core.split_items(args.part),
        inputs=args.inputs,
        outputs=args.outputs,
        safe_changes=args.safe_changes,
        cautions=args.cautions,
        explanation=args.explanation,
    )
    print(f"Added code explanation: {args.title}")
    print(f"Updated: {destination}")
    return 0


def cmd_code_chapter(args: argparse.Namespace) -> int:
    destination = core.add_codebase_chapter_entry(
        args.path,
        args.title,
        args.code_area,
        matters=args.matters,
        system_fit=args.system_fit,
        reading_order=[item.strip() for item in args.reading_order or [] if item.strip()],
        steps=[item.strip() for item in args.step or [] if item.strip()],
        important_pieces=core.split_items(args.piece),
        excerpts=[item.strip() for item in args.excerpt or [] if item.strip()],
        safe_changes=args.safe_changes,
        cautions=args.cautions,
        takeaway=args.takeaway,
    )
    print(f"Added codebase chapter: {args.title}")
    print(f"Updated: {destination}")
    return 0


def cmd_decide(args: argparse.Namespace) -> int:
    destination = core.add_decision_entry(
        args.path,
        args.title,
        entry_date=args.date,
        status=args.status,
        context=args.context,
        decision=args.decision,
        why=args.why,
        alternatives=core.split_items(args.alternative),
        tradeoffs=args.tradeoffs,
        explanation=args.explanation,
        follow_up=args.follow_up,
    )
    print(f"Added decision entry: {args.title}")
    print(f"Updated: {destination}")
    return 0


def cmd_checkpoint(args: argparse.Namespace) -> int:
    destination = core.add_checkpoint_entry(
        args.path,
        args.title,
        entry_date=args.date,
        area=args.area,
        action=args.action,
        why=args.why,
        tradeoffs=args.tradeoffs,
        risks=args.risks,
        lesson=args.lesson,
        decision=args.decision,
        notes=args.notes,
    )
    print(f"Added checkpoint entry: {args.title}")
    print(f"Updated: {destination}")
    return 0


def cmd_visual(args: argparse.Namespace) -> int:
    destination = core.add_visual_entry(
        args.path,
        args.title,
        args.type,
        description=args.description,
        data=core.parse_data_points(args.data),
        nodes=[node.strip() for node in args.node or [] if node.strip()],
        insight=args.insight,
    )
    print(f"Added visual: {args.title}")
    print(f"Updated: {destination}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    result = core.export_manual(args.path, output_dir=args.output_dir)
    print("Exported Project Yellowbrick manual:")
    print(f"Markdown: {result.manual_md}")
    print(f"Reader:   {result.reader_html}")
    print(f"PDF:      {result.manual_pdf}")
    print(f"Manifest: {result.manifest_json}")
    if result.library_index_html:
        print(f"Library:  {result.library_index_html}")
    if args.open:
        webbrowser.open(result.reader_html.as_uri())
    return 0


def cmd_library(args: argparse.Namespace) -> int:
    index = core.write_library_index()
    print(f"Project Yellowbrick library: {index}")
    if args.open:
        webbrowser.open(index.as_uri())
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="yellowbrick",
        description="Project Yellowbrick: keep AI-assisted builds understandable.",
    )
    parser.add_argument(
        "--path",
        default=".",
        help="Project directory to operate on. Defaults to the current directory.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init", help="Create Yellowbrick files in a project.")
    init_parser.add_argument("--force", action="store_true", help="Overwrite existing Yellowbrick files.")
    init_parser.set_defaults(func=cmd_init)

    status_parser = subparsers.add_parser("status", help="Check whether a project has Yellowbrick files.")
    status_parser.set_defaults(func=cmd_status)

    learn_parser = subparsers.add_parser("learn", help="Append a creator-facing learning entry.")
    learn_parser.add_argument("title", help="Short title for the learning entry.")
    learn_parser.add_argument("--date", default=core.today())
    learn_parser.add_argument("--changed")
    learn_parser.add_argument("--why")
    learn_parser.add_argument("--file", action="append", help="Relevant file. Can be repeated or comma-separated.")
    learn_parser.add_argument("--concept")
    learn_parser.add_argument("--impact")
    learn_parser.add_argument("--risks")
    learn_parser.add_argument("--verify")
    learn_parser.set_defaults(func=cmd_learn)

    explain_parser = subparsers.add_parser("explain-code", help="Append a plain-language code explanation.")
    explain_parser.add_argument("title", help="Short title for the code explanation.")
    explain_parser.add_argument("--code-area", required=True, help="File, module, function, or code path being explained.")
    explain_parser.add_argument("--date", default=core.today())
    explain_parser.add_argument("--does", help="What this code does.")
    explain_parser.add_argument("--works", help="How this code works.")
    explain_parser.add_argument("--part", action="append", help="Important function/class/section. Can be repeated or comma-separated.")
    explain_parser.add_argument("--inputs", help="Inputs this code receives.")
    explain_parser.add_argument("--outputs", help="Outputs this code produces.")
    explain_parser.add_argument("--safe-changes", help="What can safely change.")
    explain_parser.add_argument("--cautions", help="What to be careful with.")
    explain_parser.add_argument("--explanation", help="Creator-facing explanation.")
    explain_parser.set_defaults(func=cmd_explain_code)

    chapter_parser = subparsers.add_parser("code-chapter", help="Append a step-by-step codebase manual chapter.")
    chapter_parser.add_argument("title", help="Chapter title.")
    chapter_parser.add_argument("--code-area", required=True, help="File, module, subsystem, or flow being explained.")
    chapter_parser.add_argument("--matters", help="Why this chapter matters.")
    chapter_parser.add_argument("--system-fit", help="Where this code fits in the system.")
    chapter_parser.add_argument("--reading-order", action="append", help="Reading-order item. Repeat for ordered items.")
    chapter_parser.add_argument("--step", action="append", help="Walkthrough step. Repeat for ordered steps.")
    chapter_parser.add_argument("--piece", action="append", help="Important code piece. Can be repeated or comma-separated.")
    chapter_parser.add_argument("--excerpt", action="append", help="Actual code excerpt with path/line label. Repeat for multiple excerpts.")
    chapter_parser.add_argument("--safe-changes", help="How to safely change this area.")
    chapter_parser.add_argument("--cautions", help="What to be careful with.")
    chapter_parser.add_argument("--takeaway", help="Creator-facing chapter takeaway.")
    chapter_parser.set_defaults(func=cmd_code_chapter)

    decide_parser = subparsers.add_parser("decide", help="Append a technical decision entry.")
    decide_parser.add_argument("title", help="Short title for the decision.")
    decide_parser.add_argument("--date", default=core.today())
    decide_parser.add_argument(
        "--status",
        default="Accepted",
        choices=["Proposed", "Accepted", "Rejected", "Replaced"],
    )
    decide_parser.add_argument("--context")
    decide_parser.add_argument("--decision")
    decide_parser.add_argument("--why")
    decide_parser.add_argument("--alternative", action="append", help="Alternative considered. Can be repeated or comma-separated.")
    decide_parser.add_argument("--tradeoffs")
    decide_parser.add_argument("--explanation")
    decide_parser.add_argument("--follow-up")
    decide_parser.set_defaults(func=cmd_decide)

    checkpoint_parser = subparsers.add_parser("checkpoint", help="Append a human approval checkpoint.")
    checkpoint_parser.add_argument("title", help="Short title for the checkpoint.")
    checkpoint_parser.add_argument("--date", default=core.today())
    checkpoint_parser.add_argument("--area")
    checkpoint_parser.add_argument("--action")
    checkpoint_parser.add_argument("--why")
    checkpoint_parser.add_argument("--tradeoffs")
    checkpoint_parser.add_argument("--risks")
    checkpoint_parser.add_argument("--lesson")
    checkpoint_parser.add_argument(
        "--decision",
        default="Proposed",
        choices=["Proposed", "Approved", "Redirected", "Rejected"],
    )
    checkpoint_parser.add_argument("--notes")
    checkpoint_parser.set_defaults(func=cmd_checkpoint)

    visual_parser = subparsers.add_parser("visual", help="Add a chart, metric, or flow visual to the manual.")
    visual_parser.add_argument("title", help="Short title for the visual.")
    visual_parser.add_argument(
        "--type",
        required=True,
        choices=["bar", "line", "metric", "flow"],
        help="Visual type to render.",
    )
    visual_parser.add_argument("--description", help="What this visual explains.")
    visual_parser.add_argument("--data", action="append", help="Data point in label:value format. Repeat for multiple points.")
    visual_parser.add_argument("--node", action="append", help="Flow node. Repeat for multiple flow steps.")
    visual_parser.add_argument("--insight", help="Creator-facing takeaway from the visual.")
    visual_parser.set_defaults(func=cmd_visual)

    export_parser = subparsers.add_parser("export", help="Generate Markdown, browser reader HTML, and PDF manual.")
    export_parser.add_argument("--output-dir", help="Directory for generated manual files.")
    export_parser.add_argument("--open", action="store_true", help="Open the generated reader in the default browser.")
    export_parser.set_defaults(func=cmd_export)

    library_parser = subparsers.add_parser("library", help="Build the local Yellowbrick project library page.")
    library_parser.add_argument("--open", action="store_true", help="Open the local library in the default browser.")
    library_parser.set_defaults(func=cmd_library)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
