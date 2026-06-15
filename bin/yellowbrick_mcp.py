#!/usr/bin/env python3
"""Minimal MCP stdio server for Project Yellowbrick tools."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Callable


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))

import yellowbrick_core as core  # noqa: E402


def text_result(payload: Any) -> dict[str, Any]:
    return {
        "content": [
            {
                "type": "text",
                "text": json.dumps(payload, indent=2) if not isinstance(payload, str) else payload,
            }
        ]
    }


def tool_init_project(args: dict[str, Any]) -> dict[str, Any]:
    path = args.get("path", ".")
    force = bool(args.get("force", False))
    return text_result({"path": str(core.project_path(path)), "files": core.init_project(path, force=force)})


def tool_status(args: dict[str, Any]) -> dict[str, Any]:
    return text_result(core.project_status(args.get("path", ".")))


def tool_add_learning(args: dict[str, Any]) -> dict[str, Any]:
    destination = core.add_learning_entry(
        args.get("path", "."),
        args["title"],
        entry_date=args.get("date"),
        changed=args.get("changed"),
        why=args.get("why"),
        files=args.get("files") or [],
        concept=args.get("concept"),
        impact=args.get("impact"),
        risks=args.get("risks"),
        verify=args.get("verify"),
    )
    return text_result({"updated": str(destination)})


def tool_explain_code(args: dict[str, Any]) -> dict[str, Any]:
    destination = core.add_code_explanation_entry(
        args.get("path", "."),
        args["title"],
        args["code_area"],
        entry_date=args.get("date"),
        does=args.get("does"),
        works=args.get("works"),
        important_parts=args.get("important_parts") or [],
        inputs=args.get("inputs"),
        outputs=args.get("outputs"),
        safe_changes=args.get("safe_changes"),
        cautions=args.get("cautions"),
        explanation=args.get("explanation"),
    )
    return text_result({"updated": str(destination)})


def tool_code_chapter(args: dict[str, Any]) -> dict[str, Any]:
    destination = core.add_codebase_chapter_entry(
        args.get("path", "."),
        args["title"],
        args["code_area"],
        matters=args.get("matters"),
        system_fit=args.get("system_fit"),
        reading_order=args.get("reading_order") or [],
        steps=args.get("steps") or [],
        important_pieces=args.get("important_pieces") or [],
        excerpts=args.get("excerpts") or [],
        safe_changes=args.get("safe_changes"),
        cautions=args.get("cautions"),
        takeaway=args.get("takeaway"),
    )
    return text_result({"updated": str(destination)})


def tool_add_decision(args: dict[str, Any]) -> dict[str, Any]:
    destination = core.add_decision_entry(
        args.get("path", "."),
        args["title"],
        entry_date=args.get("date"),
        status=args.get("status", "Accepted"),
        context=args.get("context"),
        decision=args.get("decision"),
        why=args.get("why"),
        alternatives=args.get("alternatives") or [],
        tradeoffs=args.get("tradeoffs"),
        explanation=args.get("explanation"),
        follow_up=args.get("follow_up"),
    )
    return text_result({"updated": str(destination)})


def tool_add_checkpoint(args: dict[str, Any]) -> dict[str, Any]:
    destination = core.add_checkpoint_entry(
        args.get("path", "."),
        args["title"],
        entry_date=args.get("date"),
        area=args.get("area"),
        action=args.get("action"),
        why=args.get("why"),
        tradeoffs=args.get("tradeoffs"),
        risks=args.get("risks"),
        lesson=args.get("lesson"),
        decision=args.get("decision", "Proposed"),
        notes=args.get("notes"),
    )
    return text_result({"updated": str(destination)})


def tool_add_visual(args: dict[str, Any]) -> dict[str, Any]:
    destination = core.add_visual_entry(
        args.get("path", "."),
        args["title"],
        args["type"],
        description=args.get("description"),
        data=args.get("data") or [],
        nodes=args.get("nodes") or [],
        insight=args.get("insight"),
    )
    return text_result({"updated": str(destination)})


def tool_export_manual(args: dict[str, Any]) -> dict[str, Any]:
    result = core.export_manual(args.get("path", "."), output_dir=args.get("output_dir"))
    return text_result(
        {
            "manual_markdown": str(result.manual_md),
            "reader_html": str(result.reader_html),
            "manual_pdf": str(result.manual_pdf),
            "manifest_json": str(result.manifest_json),
            "library_reader_html": str(result.library_reader_html) if result.library_reader_html else None,
            "library_manual_pdf": str(result.library_manual_pdf) if result.library_manual_pdf else None,
            "library_index_html": str(result.library_index_html) if result.library_index_html else None,
        }
    )


def tool_library(args: dict[str, Any]) -> dict[str, Any]:
    index = core.write_library_index()
    return text_result({"library_index_html": str(index)})


TOOLS: dict[str, Callable[[dict[str, Any]], dict[str, Any]]] = {
    "yellowbrick_init_project": tool_init_project,
    "yellowbrick_status": tool_status,
    "yellowbrick_add_learning": tool_add_learning,
    "yellowbrick_explain_code": tool_explain_code,
    "yellowbrick_code_chapter": tool_code_chapter,
    "yellowbrick_add_decision": tool_add_decision,
    "yellowbrick_add_checkpoint": tool_add_checkpoint,
    "yellowbrick_add_visual": tool_add_visual,
    "yellowbrick_export_manual": tool_export_manual,
    "yellowbrick_library": tool_library,
}


TOOL_DEFINITIONS = [
    {
        "name": "yellowbrick_init_project",
        "description": "Create Project Yellowbrick files inside a project.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "path": {"type": "string"},
                "force": {"type": "boolean"},
            },
        },
    },
    {
        "name": "yellowbrick_status",
        "description": "Check whether a project has the required Yellowbrick files.",
        "inputSchema": {
            "type": "object",
            "properties": {"path": {"type": "string"}},
        },
    },
    {
        "name": "yellowbrick_add_learning",
        "description": "Add a creator-facing explanation entry to LEARNING_LOG.md.",
        "inputSchema": {
            "type": "object",
            "required": ["title"],
            "properties": {
                "path": {"type": "string"},
                "title": {"type": "string"},
                "date": {"type": "string"},
                "changed": {"type": "string"},
                "why": {"type": "string"},
                "files": {"type": "array", "items": {"type": "string"}},
                "concept": {"type": "string"},
                "impact": {"type": "string"},
                "risks": {"type": "string"},
                "verify": {"type": "string"},
            },
        },
    },
    {
        "name": "yellowbrick_explain_code",
        "description": "Add a plain-language explanation of an important file, module, function, or code path.",
        "inputSchema": {
            "type": "object",
            "required": ["title", "code_area"],
            "properties": {
                "path": {"type": "string"},
                "title": {"type": "string"},
                "code_area": {"type": "string"},
                "date": {"type": "string"},
                "does": {"type": "string"},
                "works": {"type": "string"},
                "important_parts": {"type": "array", "items": {"type": "string"}},
                "inputs": {"type": "string"},
                "outputs": {"type": "string"},
                "safe_changes": {"type": "string"},
                "cautions": {"type": "string"},
                "explanation": {"type": "string"},
            },
        },
    },
    {
        "name": "yellowbrick_code_chapter",
        "description": "Add a step-by-step chapter to CODEBASE_MANUAL.md explaining part of the codebase like a book.",
        "inputSchema": {
            "type": "object",
            "required": ["title", "code_area"],
            "properties": {
                "path": {"type": "string"},
                "title": {"type": "string"},
                "code_area": {"type": "string"},
                "matters": {"type": "string"},
                "system_fit": {"type": "string"},
                "reading_order": {"type": "array", "items": {"type": "string"}},
                "steps": {"type": "array", "items": {"type": "string"}},
                "important_pieces": {"type": "array", "items": {"type": "string"}},
                "excerpts": {"type": "array", "items": {"type": "string"}},
                "safe_changes": {"type": "string"},
                "cautions": {"type": "string"},
                "takeaway": {"type": "string"},
            },
        },
    },
    {
        "name": "yellowbrick_add_decision",
        "description": "Add a technical decision record to DECISIONS.md.",
        "inputSchema": {
            "type": "object",
            "required": ["title"],
            "properties": {
                "path": {"type": "string"},
                "title": {"type": "string"},
                "date": {"type": "string"},
                "status": {"type": "string", "enum": ["Proposed", "Accepted", "Rejected", "Replaced"]},
                "context": {"type": "string"},
                "decision": {"type": "string"},
                "why": {"type": "string"},
                "alternatives": {"type": "array", "items": {"type": "string"}},
                "tradeoffs": {"type": "string"},
                "explanation": {"type": "string"},
                "follow_up": {"type": "string"},
            },
        },
    },
    {
        "name": "yellowbrick_add_checkpoint",
        "description": "Add a human checkpoint before a high-impact AI change.",
        "inputSchema": {
            "type": "object",
            "required": ["title"],
            "properties": {
                "path": {"type": "string"},
                "title": {"type": "string"},
                "date": {"type": "string"},
                "area": {"type": "string"},
                "action": {"type": "string"},
                "why": {"type": "string"},
                "tradeoffs": {"type": "string"},
                "risks": {"type": "string"},
                "lesson": {"type": "string"},
                "decision": {"type": "string", "enum": ["Proposed", "Approved", "Redirected", "Rejected"]},
                "notes": {"type": "string"},
            },
        },
    },
    {
        "name": "yellowbrick_add_visual",
        "description": "Add a chart, metric panel, or flow diagram to VISUALS.json for rendered manual exports.",
        "inputSchema": {
            "type": "object",
            "required": ["title", "type"],
            "properties": {
                "path": {"type": "string"},
                "title": {"type": "string"},
                "type": {"type": "string", "enum": ["bar", "line", "metric", "flow"]},
                "description": {"type": "string"},
                "data": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "label": {"type": "string"},
                            "value": {"type": "number"},
                        },
                        "required": ["label", "value"],
                    },
                },
                "nodes": {"type": "array", "items": {"type": "string"}},
                "insight": {"type": "string"},
            },
        },
    },
    {
        "name": "yellowbrick_export_manual",
        "description": "Generate a complete manual as Markdown, browser reader HTML, and PDF.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "path": {"type": "string"},
                "output_dir": {"type": "string"},
            },
        },
    },
    {
        "name": "yellowbrick_library",
        "description": "Build the local Project Yellowbrick library index page.",
        "inputSchema": {
            "type": "object",
            "properties": {},
        },
    },
]


def response(message_id: Any, result: Any = None, error: Any = None) -> dict[str, Any]:
    payload = {"jsonrpc": "2.0", "id": message_id}
    if error is not None:
        payload["error"] = error
    else:
        payload["result"] = result
    return payload


def handle(message: dict[str, Any]) -> dict[str, Any] | None:
    method = message.get("method")
    message_id = message.get("id")

    try:
        if method == "initialize":
            return response(
                message_id,
                {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "project-yellowbrick", "version": "0.1.0"},
                },
            )
        if method == "notifications/initialized":
            return None
        if method == "tools/list":
            return response(message_id, {"tools": TOOL_DEFINITIONS})
        if method == "tools/call":
            params = message.get("params", {})
            name = params.get("name")
            arguments = params.get("arguments") or {}
            if name not in TOOLS:
                return response(message_id, error={"code": -32602, "message": f"Unknown tool: {name}"})
            return response(message_id, TOOLS[name](arguments))
        return response(message_id, error={"code": -32601, "message": f"Unknown method: {method}"})
    except Exception as exc:
        return response(message_id, error={"code": -32000, "message": str(exc)})


def read_messages() -> Any:
    stream = sys.stdin.buffer
    while True:
        line = stream.readline()
        if not line:
            return
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.lower().startswith(b"content-length:"):
            length = int(stripped.split(b":", 1)[1].strip())
            while True:
                header = stream.readline()
                if not header or not header.strip():
                    break
            body = stream.read(length)
            yield json.loads(body.decode("utf-8"))
        else:
            yield json.loads(stripped.decode("utf-8"))


def main() -> int:
    for message in read_messages():
        reply = handle(message)
        if reply is not None:
            print(json.dumps(reply), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
