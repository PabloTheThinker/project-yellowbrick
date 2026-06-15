"""Core Project Yellowbrick operations shared by CLI and MCP tools."""

from __future__ import annotations

import html
import json
import re
import shutil
import textwrap
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any


FRAMEWORK_ROOT = Path(__file__).resolve().parents[1]
TEMPLATES_DIR = FRAMEWORK_ROOT / "templates"
WEB_TEMPLATE = FRAMEWORK_ROOT / "web" / "reader.html"
LIBRARY_DIR = FRAMEWORK_ROOT / "yellowbrick-library"
LIBRARY_MANUALS_DIR = LIBRARY_DIR / "manuals"

REQUIRED_FILES = {
    "YELLOWBRICK.md": TEMPLATES_DIR / "YELLOWBRICK.project.md",
    "DECISIONS.md": TEMPLATES_DIR / "DECISIONS.md",
    "LEARNING_LOG.md": TEMPLATES_DIR / "LEARNING_LOG.md",
    "CODE_EXPLANATIONS.md": TEMPLATES_DIR / "CODE_EXPLANATIONS.md",
    "CODEBASE_MANUAL.md": TEMPLATES_DIR / "CODEBASE_MANUAL.md",
    "CHECKPOINTS.md": TEMPLATES_DIR / "CHECKPOINTS.md",
    "VISUALS.json": TEMPLATES_DIR / "VISUALS.json",
    "AGENTS.md": FRAMEWORK_ROOT / "AGENTS.md",
}


@dataclass(frozen=True)
class ExportResult:
    manual_md: Path
    reader_html: Path
    manual_pdf: Path
    manifest_json: Path
    library_reader_html: Path | None = None
    library_manual_pdf: Path | None = None
    library_index_html: Path | None = None


def today() -> str:
    return date.today().isoformat()


def project_path(raw_path: str) -> Path:
    return Path(raw_path).expanduser().resolve()


def ensure_project(path: Path) -> None:
    if not path.exists():
        raise ValueError(f"Project path does not exist: {path}")
    if not path.is_dir():
        raise ValueError(f"Project path is not a directory: {path}")


def split_items(values: list[str] | None) -> list[str]:
    if not values:
        return []
    items: list[str] = []
    for value in values:
        for part in value.split(","):
            item = part.strip()
            if item:
                items.append(item)
    return items


def bullet_list(items: list[str], fallback: str = "TBD") -> str:
    if not items:
        return fallback
    return "\n".join(f"- {item}" for item in items)


def append_section(path: Path, content: str) -> None:
    if not path.exists():
        raise ValueError(f"Missing {path.name}. Run `yellowbrick init` first.")
    existing = path.read_text(encoding="utf-8")
    prefix = "" if existing.endswith("\n") else "\n"
    path.write_text(existing + prefix + "\n" + content.rstrip() + "\n", encoding="utf-8")


def init_project(raw_path: str, force: bool = False) -> dict[str, str]:
    target = project_path(raw_path)
    ensure_project(target)

    results: dict[str, str] = {}
    for filename, source in REQUIRED_FILES.items():
        destination = target / filename
        existed = destination.exists()
        if existed and not force:
            results[filename] = "kept"
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        results[filename] = "overwritten" if existed else "created"
    return results


def project_status(raw_path: str) -> dict[str, Any]:
    target = project_path(raw_path)
    ensure_project(target)

    files: dict[str, str] = {}
    missing: list[str] = []
    for filename in REQUIRED_FILES:
        file_path = target / filename
        if file_path.exists():
            files[filename] = "present"
        else:
            files[filename] = "missing"
            missing.append(filename)
    return {
        "path": str(target),
        "files": files,
        "missing": missing,
        "ready": not missing,
    }


def add_learning_entry(
    raw_path: str,
    title: str,
    entry_date: str | None = None,
    changed: str | None = None,
    why: str | None = None,
    files: list[str] | None = None,
    concept: str | None = None,
    impact: str | None = None,
    risks: str | None = None,
    verify: str | None = None,
) -> Path:
    target = project_path(raw_path)
    ensure_project(target)
    content = f"""## {entry_date or today()} - {title}

What changed:
{changed or "TBD"}

Why it changed:
{why or "TBD"}

Files to understand:
{bullet_list(files or [])}

Concept to understand:
{concept or "TBD"}

How this affects the project:
{impact or "TBD"}

Risks or tradeoffs:
{risks or "TBD"}

What to verify manually:
{verify or "TBD"}"""
    destination = target / "LEARNING_LOG.md"
    append_section(destination, content)
    return destination


def add_code_explanation_entry(
    raw_path: str,
    title: str,
    code_area: str,
    entry_date: str | None = None,
    does: str | None = None,
    works: str | None = None,
    important_parts: list[str] | None = None,
    inputs: str | None = None,
    outputs: str | None = None,
    safe_changes: str | None = None,
    cautions: str | None = None,
    explanation: str | None = None,
) -> Path:
    target = project_path(raw_path)
    ensure_project(target)
    content = f"""## {entry_date or today()} - {title}

Code area:
`{code_area}`

What this code does:
{does or "TBD"}

How it works:
{works or "TBD"}

Important functions, classes, or sections:
{bullet_list(important_parts or [])}

Inputs:
{inputs or "TBD"}

Outputs:
{outputs or "TBD"}

What can safely change:
{safe_changes or "TBD"}

What to be careful with:
{cautions or "TBD"}

Creator explanation:
{explanation or "TBD"}"""
    destination = target / "CODE_EXPLANATIONS.md"
    append_section(destination, content)
    return destination


def numbered_list(items: list[str], fallback: str = "TBD") -> str:
    if not items:
        return fallback
    return "\n".join(f"{index}. {item}" for index, item in enumerate(items, start=1))


def add_codebase_chapter_entry(
    raw_path: str,
    title: str,
    code_area: str,
    matters: str | None = None,
    system_fit: str | None = None,
    reading_order: list[str] | None = None,
    steps: list[str] | None = None,
    important_pieces: list[str] | None = None,
    excerpts: list[str] | None = None,
    safe_changes: str | None = None,
    cautions: str | None = None,
    takeaway: str | None = None,
) -> Path:
    target = project_path(raw_path)
    ensure_project(target)
    content = f"""## {title}

Code area:
`{code_area}`

Why this chapter matters:
{matters or "TBD"}

Where this fits in the system:
{system_fit or "TBD"}

Reading order:
{numbered_list(reading_order or [])}

Step-by-step walkthrough:
{numbered_list(steps or [])}

Important code pieces:
{bullet_list(important_pieces or [])}

Code excerpts:
{("\n\n".join(excerpts or []) if excerpts else "TBD")}

How to safely change this area:
{safe_changes or "TBD"}

What to be careful with:
{cautions or "TBD"}

Creator takeaway:
{takeaway or "TBD"}"""
    destination = target / "CODEBASE_MANUAL.md"
    append_section(destination, content)
    return destination


def add_decision_entry(
    raw_path: str,
    title: str,
    entry_date: str | None = None,
    status: str = "Accepted",
    context: str | None = None,
    decision: str | None = None,
    why: str | None = None,
    alternatives: list[str] | None = None,
    tradeoffs: str | None = None,
    explanation: str | None = None,
    follow_up: str | None = None,
) -> Path:
    target = project_path(raw_path)
    ensure_project(target)
    content = f"""## {entry_date or today()} - {title}

Status: {status}

Context:
{context or "TBD"}

Decision:
{decision or "TBD"}

Why:
{why or "TBD"}

Alternatives:
{bullet_list(alternatives or [])}

Tradeoffs:
{tradeoffs or "TBD"}

Creator Explanation:
{explanation or "TBD"}

Follow-up:
{follow_up or "TBD"}"""
    destination = target / "DECISIONS.md"
    append_section(destination, content)
    return destination


def add_checkpoint_entry(
    raw_path: str,
    title: str,
    entry_date: str | None = None,
    area: str | None = None,
    action: str | None = None,
    why: str | None = None,
    tradeoffs: str | None = None,
    risks: str | None = None,
    lesson: str | None = None,
    decision: str = "Proposed",
    notes: str | None = None,
) -> Path:
    target = project_path(raw_path)
    ensure_project(target)
    content = f"""## {entry_date or today()} - {title}

Area:
{area or "TBD"}

What I am about to do:
{action or "TBD"}

Why it matters:
{why or "TBD"}

Tradeoffs:
{tradeoffs or "TBD"}

What could go wrong:
{risks or "TBD"}

What you should understand first:
{lesson or "TBD"}

Decision:
{decision}

Notes:
{notes or "TBD"}"""
    destination = target / "CHECKPOINTS.md"
    append_section(destination, content)
    return destination


def load_visuals(raw_path: str) -> list[dict[str, Any]]:
    target = project_path(raw_path)
    visuals_path = target / "VISUALS.json"
    if not visuals_path.exists():
        return []
    payload = json.loads(visuals_path.read_text(encoding="utf-8") or "{}")
    visuals = payload.get("visuals", [])
    if not isinstance(visuals, list):
        raise ValueError("VISUALS.json must contain a `visuals` list.")
    return visuals


def save_visuals(raw_path: str, visuals: list[dict[str, Any]]) -> Path:
    target = project_path(raw_path)
    ensure_project(target)
    destination = target / "VISUALS.json"
    destination.write_text(json.dumps({"visuals": visuals}, indent=2) + "\n", encoding="utf-8")
    return destination


def parse_data_points(values: list[str] | None) -> list[dict[str, Any]]:
    points: list[dict[str, Any]] = []
    for value in values or []:
        if ":" not in value:
            raise ValueError("Visual data must use `label:value` format.")
        label, raw_number = value.split(":", 1)
        points.append({"label": label.strip(), "value": float(raw_number.strip())})
    return points


def add_visual_entry(
    raw_path: str,
    title: str,
    visual_type: str,
    description: str | None = None,
    data: list[dict[str, Any]] | None = None,
    nodes: list[str] | None = None,
    insight: str | None = None,
) -> Path:
    if visual_type not in {"bar", "line", "metric", "flow"}:
        raise ValueError("Visual type must be one of: bar, line, metric, flow.")
    target = project_path(raw_path)
    ensure_project(target)
    visuals = load_visuals(raw_path)
    visual: dict[str, Any] = {
        "title": title,
        "type": visual_type,
        "description": description or "",
        "insight": insight or "",
    }
    if visual_type in {"bar", "line", "metric"}:
        points = data or []
        if not points:
            raise ValueError("Bar, line, and metric visuals require data points.")
        visual["data"] = points
    if visual_type == "flow":
        flow_nodes = nodes or []
        if not flow_nodes:
            raise ValueError("Flow visuals require nodes.")
        visual["nodes"] = flow_nodes
    visuals.append(visual)
    return save_visuals(raw_path, visuals)


def read_optional(path: Path) -> str:
    if not path.exists():
        return f"_Missing file: `{path.name}`_"
    return path.read_text(encoding="utf-8").strip()


def project_title(raw_path: str) -> str:
    target = project_path(raw_path)
    manual = target / "YELLOWBRICK.md"
    if manual.exists():
        in_code = False
        for line in manual.read_text(encoding="utf-8").splitlines():
            if line.startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            if line.startswith("# "):
                title = line[2:].strip()
                if title and title != "Project Yellowbrick Manual":
                    return title
                break
    return target.name


def build_manual_markdown(raw_path: str) -> str:
    target = project_path(raw_path)
    ensure_project(target)
    title = project_title(raw_path)
    generated = today()
    sections = [
        ("Project Road Map", read_optional(target / "YELLOWBRICK.md")),
        ("Technical Decisions", read_optional(target / "DECISIONS.md")),
        ("Learning Log", read_optional(target / "LEARNING_LOG.md")),
        ("Codebase Manual", read_optional(target / "CODEBASE_MANUAL.md")),
        ("Code Explanations", read_optional(target / "CODE_EXPLANATIONS.md")),
        ("Human Checkpoints", read_optional(target / "CHECKPOINTS.md")),
        ("Visual Manual", build_visuals_markdown(load_visuals(raw_path))),
        ("Agent Operating Rules", read_optional(target / "AGENTS.md")),
    ]
    body = "\n\n".join(f"# {name}\n\n{content}" for name, content in sections)
    return f"""# {title}

Project Yellowbrick Manual

Generated: {generated}

This manual was assembled from the project's Yellowbrick files. It is meant to be read by the creator as a living technical guide, not as static after-the-fact documentation.

{body}
"""


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "yellowbrick-manual"


def markdown_to_blocks(markdown: str) -> list[dict[str, Any]]:
    blocks: list[dict[str, Any]] = []
    paragraph: list[str] = []
    in_code = False
    code_lines: list[str] = []

    def flush_paragraph() -> None:
        nonlocal paragraph
        if paragraph:
            blocks.append({"type": "p", "text": " ".join(line.strip() for line in paragraph)})
            paragraph = []

    for raw_line in markdown.splitlines():
        line = raw_line.rstrip()
        if line.startswith("```"):
            if in_code:
                blocks.append({"type": "code", "text": "\n".join(code_lines)})
                code_lines = []
                in_code = False
            else:
                flush_paragraph()
                in_code = True
            continue
        if in_code:
            code_lines.append(line)
            continue
        if not line.strip():
            flush_paragraph()
            continue
        if line.startswith("#"):
            flush_paragraph()
            depth = len(line) - len(line.lstrip("#"))
            blocks.append({"type": f"h{min(depth, 3)}", "text": line[depth:].strip()})
            continue
        if line.startswith("- "):
            flush_paragraph()
            blocks.append({"type": "li", "text": line[2:].strip()})
            continue
        if re.match(r"^\d+\. ", line):
            flush_paragraph()
            blocks.append({"type": "li", "text": re.sub(r"^\d+\. ", "", line).strip()})
            continue
        paragraph.append(line)

    flush_paragraph()
    if code_lines:
        blocks.append({"type": "code", "text": "\n".join(code_lines)})
    return blocks


def markdown_to_reader_html(
    markdown: str,
    title: str,
    visuals: list[dict[str, Any]] | None = None,
    library_href: str = "",
    pdf_href: str = "manual.pdf",
) -> str:
    blocks = markdown_to_blocks(markdown)
    content: list[str] = []
    in_list = False

    def close_list() -> None:
        nonlocal in_list
        if in_list:
            content.append("</ul>")
            in_list = False

    for block in blocks:
        block_type = block["type"]
        text = html.escape(block["text"])
        if block_type == "li":
            if not in_list:
                content.append("<ul>")
                in_list = True
            content.append(f"<li>{format_inline(text)}</li>")
            continue
        close_list()
        if block_type in {"h1", "h2", "h3"}:
            content.append(f"<{block_type}>{format_inline(text)}</{block_type}>")
        elif block_type == "code":
            content.append(f"<pre><code>{text}</code></pre>")
        else:
            content.append(f"<p>{format_inline(text)}</p>")
    close_list()

    if visuals:
        content.append(render_visuals_html(visuals))

    template = WEB_TEMPLATE.read_text(encoding="utf-8")
    return template.replace("__YELLOWBRICK_TITLE__", html.escape(title)).replace(
        "__YELLOWBRICK_CONTENT__",
        "\n".join(content),
    ).replace("__YELLOWBRICK_LIBRARY_HREF__", html.escape(library_href)).replace(
        "__YELLOWBRICK_PDF_HREF__",
        html.escape(pdf_href),
    )


def build_visuals_markdown(visuals: list[dict[str, Any]]) -> str:
    if not visuals:
        return "No visuals have been added yet."
    sections: list[str] = []
    for visual in visuals:
        title = visual.get("title", "Untitled visual")
        visual_type = visual.get("type", "visual")
        description = visual.get("description") or "No description provided."
        insight = visual.get("insight") or "No key insight provided."
        sections.append(
            f"## {title}\n\n"
            f"Type: {visual_type}\n\n"
            f"Description: {description}\n\n"
            f"Key insight: {insight}"
        )
    return "\n\n".join(sections)


def visual_values(visual: dict[str, Any]) -> list[tuple[str, float]]:
    values: list[tuple[str, float]] = []
    for point in visual.get("data", []):
        label = str(point.get("label", ""))
        try:
            number = float(point.get("value", 0))
        except (TypeError, ValueError):
            number = 0.0
        values.append((label, number))
    return values


def render_visuals_html(visuals: list[dict[str, Any]]) -> str:
    cards = ['<section class="visual-gallery" aria-label="Project visuals">', "<h1>Visual Appendix</h1>"]
    for visual in visuals:
        title = html.escape(str(visual.get("title", "Untitled visual")))
        description = html.escape(str(visual.get("description") or ""))
        insight = html.escape(str(visual.get("insight") or ""))
        cards.append('<figure class="visual-card">')
        cards.append(f"<figcaption><strong>{title}</strong>")
        if description:
            cards.append(f"<span>{description}</span>")
        cards.append("</figcaption>")
        cards.append(render_visual_svg(visual))
        if insight:
            cards.append(f'<p class="visual-insight">{insight}</p>')
        cards.append("</figure>")
    cards.append("</section>")
    return "\n".join(cards)


def render_visual_svg(visual: dict[str, Any]) -> str:
    visual_type = visual.get("type")
    if visual_type == "line":
        return render_line_svg(visual)
    if visual_type == "metric":
        return render_metric_svg(visual)
    if visual_type == "flow":
        return render_flow_svg(visual)
    return render_bar_svg(visual)


def render_bar_svg(visual: dict[str, Any]) -> str:
    values = visual_values(visual)
    width, height = 720, 360
    left, top, bottom = 70, 34, 74
    chart_width = width - left - 34
    chart_height = height - top - bottom
    max_value = max([value for _, value in values] or [1])
    bar_gap = 12
    bar_width = max(22, (chart_width - bar_gap * max(0, len(values) - 1)) / max(1, len(values)))
    parts = [f'<svg class="yellowbrick-chart" viewBox="0 0 {width} {height}" role="img">']
    parts.append('<rect x="0" y="0" width="720" height="360" rx="12" fill="#fff7e6"/>')
    parts.append(f'<line x1="{left}" y1="{top}" x2="{left}" y2="{height-bottom}" stroke="#9c8358" stroke-width="2"/>')
    parts.append(f'<line x1="{left}" y1="{height-bottom}" x2="{width-24}" y2="{height-bottom}" stroke="#9c8358" stroke-width="2"/>')
    for index, (label, value) in enumerate(values):
        x = left + index * (bar_width + bar_gap)
        bar_height = 0 if max_value == 0 else (value / max_value) * chart_height
        y = height - bottom - bar_height
        parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width:.1f}" height="{bar_height:.1f}" rx="5" fill="#d99b16"/>')
        parts.append(f'<text x="{x + bar_width / 2:.1f}" y="{y - 8:.1f}" text-anchor="middle" font-size="14" fill="#3b2d15">{value:g}</text>')
        parts.append(f'<text x="{x + bar_width / 2:.1f}" y="{height - 36}" text-anchor="middle" font-size="13" fill="#3b2d15">{html.escape(label[:14])}</text>')
    parts.append("</svg>")
    return "".join(parts)


def render_line_svg(visual: dict[str, Any]) -> str:
    values = visual_values(visual)
    width, height = 720, 360
    left, top, bottom = 70, 34, 74
    chart_width = width - left - 34
    chart_height = height - top - bottom
    max_value = max([value for _, value in values] or [1])
    min_value = min([value for _, value in values] or [0])
    span = max(max_value - min_value, 1)
    points: list[tuple[float, float, str, float]] = []
    for index, (label, value) in enumerate(values):
        x = left + (chart_width * index / max(1, len(values) - 1))
        y = height - bottom - ((value - min_value) / span) * chart_height
        points.append((x, y, label, value))
    polyline = " ".join(f"{x:.1f},{y:.1f}" for x, y, _, _ in points)
    parts = [f'<svg class="yellowbrick-chart" viewBox="0 0 {width} {height}" role="img">']
    parts.append('<rect x="0" y="0" width="720" height="360" rx="12" fill="#fff7e6"/>')
    parts.append(f'<line x1="{left}" y1="{top}" x2="{left}" y2="{height-bottom}" stroke="#9c8358" stroke-width="2"/>')
    parts.append(f'<line x1="{left}" y1="{height-bottom}" x2="{width-24}" y2="{height-bottom}" stroke="#9c8358" stroke-width="2"/>')
    parts.append(f'<polyline points="{polyline}" fill="none" stroke="#1f7a68" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>')
    for x, y, label, value in points:
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#d99b16"/>')
        parts.append(f'<text x="{x:.1f}" y="{y - 12:.1f}" text-anchor="middle" font-size="13" fill="#3b2d15">{value:g}</text>')
        parts.append(f'<text x="{x:.1f}" y="{height - 36}" text-anchor="middle" font-size="13" fill="#3b2d15">{html.escape(label[:14])}</text>')
    parts.append("</svg>")
    return "".join(parts)


def render_metric_svg(visual: dict[str, Any]) -> str:
    values = visual_values(visual)
    width, height = 720, 260
    parts = [f'<svg class="yellowbrick-chart metric-chart" viewBox="0 0 {width} {height}" role="img">']
    parts.append('<rect x="0" y="0" width="720" height="260" rx="12" fill="#fff7e6"/>')
    card_width = (width - 80) / max(1, len(values))
    for index, (label, value) in enumerate(values):
        x = 40 + index * card_width
        parts.append(f'<rect x="{x:.1f}" y="42" width="{card_width - 18:.1f}" height="176" rx="10" fill="#ffffff" stroke="#d0b989"/>')
        parts.append(f'<text x="{x + (card_width - 18) / 2:.1f}" y="120" text-anchor="middle" font-size="42" font-weight="700" fill="#6d4c05">{value:g}</text>')
        parts.append(f'<text x="{x + (card_width - 18) / 2:.1f}" y="156" text-anchor="middle" font-size="15" fill="#3b2d15">{html.escape(label[:22])}</text>')
    parts.append("</svg>")
    return "".join(parts)


def render_flow_svg(visual: dict[str, Any]) -> str:
    nodes = [str(node) for node in visual.get("nodes", [])]
    width = 720
    node_height = 70
    gap = 28
    height = 60 + len(nodes) * (node_height + gap)
    parts = [f'<svg class="yellowbrick-chart flow-chart" viewBox="0 0 {width} {height}" role="img">']
    parts.append(f'<rect x="0" y="0" width="{width}" height="{height}" rx="12" fill="#fff7e6"/>')
    for index, node in enumerate(nodes):
        x, y = 94, 34 + index * (node_height + gap)
        parts.append(f'<rect x="{x}" y="{y}" width="532" height="{node_height}" rx="10" fill="#ffffff" stroke="#d0b989" stroke-width="2"/>')
        wrapped = textwrap.wrap(node, width=48)[:2]
        if len(textwrap.wrap(node, width=48)) > 2:
            wrapped[-1] = wrapped[-1].rstrip(".") + "..."
        start_y = y + 31 if len(wrapped) == 1 else y + 27
        for line_index, line in enumerate(wrapped):
            parts.append(f'<text x="{x + 266}" y="{start_y + line_index * 20}" text-anchor="middle" font-size="16" fill="#3b2d15">{html.escape(line)}</text>')
        if index < len(nodes) - 1:
            x_mid = x + 266
            y1 = y + node_height
            y2 = y1 + gap - 8
            parts.append(f'<line x1="{x_mid}" y1="{y1}" x2="{x_mid}" y2="{y2}" stroke="#1f7a68" stroke-width="3"/>')
            parts.append(f'<polygon points="{x_mid-7},{y2-1} {x_mid+7},{y2-1} {x_mid},{y2+10}" fill="#1f7a68"/>')
    parts.append("</svg>")
    return "".join(parts)


def format_inline(text: str) -> str:
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"_([^_]+)_", r"<em>\1</em>", text)
    return text


def pdf_escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def wrap_pdf_lines(markdown: str, width: int = 84) -> list[str]:
    lines: list[str] = []
    for raw_line in markdown.splitlines():
        line = re.sub(r"[#*_`>|]", "", raw_line).strip()
        if not line:
            lines.append("")
            continue
        if raw_line.startswith("#"):
            lines.append(line.upper())
            lines.append("")
            continue
        wrapped = textwrap.wrap(line, width=width) or [""]
        lines.extend(wrapped)
    return lines


def pdf_text(text: str, x: float, y: float, size: int = 11, weight: str = "F1") -> str:
    return f"BT /{weight} {size} Tf {x:.1f} {y:.1f} Td ({pdf_escape(text)}) Tj ET"


def pdf_rect(x: float, y: float, width: float, height: float, fill: str = "0.86 0.61 0.09") -> str:
    return f"q {fill} rg {x:.1f} {y:.1f} {width:.1f} {height:.1f} re f Q"


def pdf_line(x1: float, y1: float, x2: float, y2: float, stroke: str = "0.20 0.45 0.38", width: float = 2) -> str:
    return f"q {stroke} RG {width:.1f} w {x1:.1f} {y1:.1f} m {x2:.1f} {y2:.1f} l S Q"


def visual_pdf_stream(visual: dict[str, Any], page_number: int, total_pages: int) -> str:
    visual_type = visual.get("type", "bar")
    commands = [
        pdf_rect(42, 54, 528, 684, "1.00 0.97 0.90"),
        pdf_text(str(visual.get("title", "Untitled visual"))[:62], 72, 700, 18),
    ]
    description = str(visual.get("description") or "")
    if description:
        for index, line in enumerate(textwrap.wrap(description, width=82)[:3]):
            commands.append(pdf_text(line, 72, 674 - index * 15, 10))
    if visual_type == "line":
        commands.extend(line_pdf_commands(visual))
    elif visual_type == "metric":
        commands.extend(metric_pdf_commands(visual))
    elif visual_type == "flow":
        commands.extend(flow_pdf_commands(visual))
    else:
        commands.extend(bar_pdf_commands(visual))
    insight = str(visual.get("insight") or "")
    if insight:
        commands.append(pdf_text("Key insight:", 72, 116, 11))
        for index, line in enumerate(textwrap.wrap(insight, width=80)[:3]):
            commands.append(pdf_text(line, 72, 99 - index * 14, 10))
    commands.append(pdf_text(f"Page {page_number} of {total_pages}", 72, 34, 9))
    return "\n".join(commands)


def bar_pdf_commands(visual: dict[str, Any]) -> list[str]:
    values = visual_values(visual)
    if not values:
        return [pdf_text("No data points provided.", 72, 520, 11)]
    left, base, chart_width, chart_height = 82, 236, 448, 300
    max_value = max([value for _, value in values] or [1])
    max_value = max(max_value, 1)
    bar_gap = 10
    bar_width = max(16, (chart_width - bar_gap * max(0, len(values) - 1)) / len(values))
    commands = [
        pdf_line(left, base, left, base + chart_height, "0.61 0.51 0.35", 1.5),
        pdf_line(left, base, left + chart_width, base, "0.61 0.51 0.35", 1.5),
    ]
    for index, (label, value) in enumerate(values):
        x = left + index * (bar_width + bar_gap)
        height = (value / max_value) * chart_height
        y = base
        commands.append(pdf_rect(x, y, bar_width, height, "0.85 0.61 0.09"))
        commands.append(pdf_text(f"{value:g}", x, y + height + 10, 9))
        commands.append(pdf_text(label[:12], x, base - 18, 8))
    return commands


def line_pdf_commands(visual: dict[str, Any]) -> list[str]:
    values = visual_values(visual)
    if not values:
        return [pdf_text("No data points provided.", 72, 520, 11)]
    left, base, chart_width, chart_height = 82, 236, 448, 300
    max_value = max([value for _, value in values] or [1])
    min_value = min([value for _, value in values] or [0])
    span = max(max_value - min_value, 1)
    points: list[tuple[float, float, str, float]] = []
    for index, (label, value) in enumerate(values):
        x = left + chart_width * index / max(1, len(values) - 1)
        y = base + ((value - min_value) / span) * chart_height
        points.append((x, y, label, value))
    commands = [
        pdf_line(left, base, left, base + chart_height, "0.61 0.51 0.35", 1.5),
        pdf_line(left, base, left + chart_width, base, "0.61 0.51 0.35", 1.5),
    ]
    for index, point in enumerate(points):
        x, y, label, value = point
        commands.append(pdf_rect(x - 3, y - 3, 6, 6, "0.85 0.61 0.09"))
        commands.append(pdf_text(f"{value:g}", x - 10, y + 10, 8))
        commands.append(pdf_text(label[:12], x - 14, base - 18, 8))
        if index:
            prev_x, prev_y, _, _ = points[index - 1]
            commands.append(pdf_line(prev_x, prev_y, x, y, "0.12 0.48 0.41", 2.5))
    return commands


def metric_pdf_commands(visual: dict[str, Any]) -> list[str]:
    values = visual_values(visual)
    if not values:
        return [pdf_text("No data points provided.", 72, 520, 11)]
    commands: list[str] = []
    card_width = 448 / max(1, len(values))
    for index, (label, value) in enumerate(values):
        x = 82 + index * card_width
        commands.append(pdf_rect(x, 330, card_width - 12, 160, "1 1 1"))
        commands.append(pdf_text(f"{value:g}", x + 24, 414, 30))
        commands.append(pdf_text(label[:26], x + 24, 382, 11))
    return commands


def flow_pdf_commands(visual: dict[str, Any]) -> list[str]:
    nodes = [str(node) for node in visual.get("nodes", [])]
    if not nodes:
        return [pdf_text("No flow nodes provided.", 72, 520, 11)]
    commands: list[str] = []
    box_height = 42
    gap = 26
    y = 566
    for index, node in enumerate(nodes[:8]):
        commands.append(pdf_rect(102, y, 408, box_height, "1 1 1"))
        wrapped = textwrap.wrap(node, width=54)[:2]
        if len(textwrap.wrap(node, width=54)) > 2:
            wrapped[-1] = wrapped[-1].rstrip(".") + "..."
        for line_index, line in enumerate(wrapped):
            commands.append(pdf_text(line, 122, y + 23 - line_index * 13, 10))
        if index < min(len(nodes), 8) - 1:
            commands.append(pdf_line(306, y, 306, y - gap + 4, "0.12 0.48 0.41", 2))
        y -= box_height + gap
    return commands


def write_simple_pdf(path: Path, title: str, markdown: str, visuals: list[dict[str, Any]] | None = None) -> None:
    # Minimal dependency-free PDF writer for readable manuals with vector visuals.
    lines = wrap_pdf_lines(markdown)
    pages: list[list[str]] = []
    current: list[str] = []
    for line in lines:
        current.append(line)
        if len(current) >= 42:
            pages.append(current)
            current = []
    if current:
        pages.append(current)

    objects: list[bytes] = []

    def add_object(data: str) -> int:
        objects.append(data.encode("latin-1", errors="replace"))
        return len(objects)

    font_id = add_object("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
    page_ids: list[int] = []
    visuals = visuals or []
    total_pages = len(pages) + len(visuals)

    for page_number, page_lines in enumerate(pages, start=1):
        text_commands = ["BT", "/F1 11 Tf", "72 760 Td", "14 TL"]
        for index, line in enumerate(page_lines):
            if index:
                text_commands.append("T*")
            text_commands.append(f"({pdf_escape(line)}) Tj")
        text_commands.extend(["T*", f"(Page {page_number} of {len(pages)}) Tj", "ET"])
        stream = "\n".join(text_commands)
        content_id = add_object(f"<< /Length {len(stream.encode('latin-1', errors='replace'))} >>\nstream\n{stream}\nendstream")
        page_id = add_object(
            f"<< /Type /Page /Parent 0 0 R /MediaBox [0 0 612 792] "
            f"/Resources << /Font << /F1 {font_id} 0 R >> >> /Contents {content_id} 0 R >>"
        )
        page_ids.append(page_id)

    for visual_index, visual in enumerate(visuals, start=1):
        page_number = len(pages) + visual_index
        stream = visual_pdf_stream(visual, page_number, total_pages)
        content_id = add_object(f"<< /Length {len(stream.encode('latin-1', errors='replace'))} >>\nstream\n{stream}\nendstream")
        page_id = add_object(
            f"<< /Type /Page /Parent 0 0 R /MediaBox [0 0 612 792] "
            f"/Resources << /Font << /F1 {font_id} 0 R >> >> /Contents {content_id} 0 R >>"
        )
        page_ids.append(page_id)

    kids = " ".join(f"{page_id} 0 R" for page_id in page_ids)
    pages_id = add_object(f"<< /Type /Pages /Kids [{kids}] /Count {len(page_ids)} >>")

    # Patch page parent references now that /Pages exists.
    for page_id in page_ids:
        objects[page_id - 1] = objects[page_id - 1].replace(b"/Parent 0 0 R", f"/Parent {pages_id} 0 R".encode("ascii"))

    catalog_id = add_object(f"<< /Type /Catalog /Pages {pages_id} 0 R >>")
    info_id = add_object(f"<< /Title ({pdf_escape(title)}) /Producer (Project Yellowbrick) >>")

    output = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for index, obj in enumerate(objects, start=1):
        offsets.append(len(output))
        output.extend(f"{index} 0 obj\n".encode("ascii"))
        output.extend(obj)
        output.extend(b"\nendobj\n")
    xref_start = len(output)
    output.extend(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
    output.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        output.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    output.extend(
        f"trailer\n<< /Size {len(objects) + 1} /Root {catalog_id} 0 R /Info {info_id} 0 R >>\n"
        f"startxref\n{xref_start}\n%%EOF\n".encode("ascii")
    )
    path.write_bytes(output)


def relative_link(from_dir: Path, target: Path) -> str:
    try:
        return target.relative_to(from_dir).as_posix()
    except ValueError:
        return target.as_posix()


def save_to_library(
    title: str,
    project: Path,
    manual_md: Path,
    manual_pdf: Path,
    visual_count: int,
    markdown: str,
    visuals: list[dict[str, Any]],
) -> tuple[Path, Path, Path]:
    slug = slugify(title)
    destination = LIBRARY_MANUALS_DIR / slug
    destination.mkdir(parents=True, exist_ok=True)

    library_md = destination / "manual.md"
    library_reader = destination / "reader.html"
    library_pdf = destination / "manual.pdf"
    library_manifest = destination / "manifest.json"

    shutil.copyfile(manual_md, library_md)
    library_reader.write_text(
        markdown_to_reader_html(
            markdown,
            title,
            visuals,
            library_href="../../index.html",
            pdf_href="manual.pdf",
        ),
        encoding="utf-8",
    )
    shutil.copyfile(manual_pdf, library_pdf)
    library_manifest.write_text(
        json.dumps(
            {
                "title": title,
                "slug": slug,
                "project_path": str(project),
                "updated": today(),
                "reader": "reader.html",
                "pdf": "manual.pdf",
                "markdown": "manual.md",
                "visual_count": visual_count,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    library_index = write_library_index()
    return library_reader, library_pdf, library_index


def library_entries() -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    if not LIBRARY_MANUALS_DIR.exists():
        return entries
    for manifest_path in sorted(LIBRARY_MANUALS_DIR.glob("*/manifest.json")):
        entry = json.loads(manifest_path.read_text(encoding="utf-8"))
        manual_dir = manifest_path.parent
        entry["reader_href"] = relative_link(LIBRARY_DIR, manual_dir / entry["reader"])
        entry["pdf_href"] = relative_link(LIBRARY_DIR, manual_dir / entry["pdf"])
        entry["markdown_href"] = relative_link(LIBRARY_DIR, manual_dir / entry["markdown"])
        entries.append(entry)
    return sorted(entries, key=lambda item: (item.get("updated", ""), item.get("title", "")), reverse=True)


def write_library_index() -> Path:
    LIBRARY_DIR.mkdir(parents=True, exist_ok=True)
    entries = library_entries()
    catalog_path = LIBRARY_DIR / "catalog.json"
    index_path = LIBRARY_DIR / "index.html"
    catalog_path.write_text(json.dumps({"manuals": entries}, indent=2) + "\n", encoding="utf-8")
    index_path.write_text(render_library_html(entries), encoding="utf-8")
    return index_path


def render_library_html(entries: list[dict[str, Any]]) -> str:
    cards: list[str] = []
    for entry in entries:
        title = html.escape(str(entry.get("title", "Untitled project")))
        project_path = html.escape(str(entry.get("project_path", "")))
        updated = html.escape(str(entry.get("updated", "")))
        visual_count = html.escape(str(entry.get("visual_count", 0)))
        reader_href = html.escape(str(entry.get("reader_href", "#")))
        pdf_href = html.escape(str(entry.get("pdf_href", "#")))
        markdown_href = html.escape(str(entry.get("markdown_href", "#")))
        initials = "".join(word[:1] for word in title.split()[:2]).upper() or "YB"
        cards.append(
            f"""
            <article class="book-card">
              <a class="cover" href="{reader_href}" aria-label="Open {title}">
                <span>{html.escape(initials)}</span>
              </a>
              <div class="book-meta">
                <h2><a href="{reader_href}">{title}</a></h2>
                <p>{project_path}</p>
                <div class="book-stats">
                  <span>Updated {updated}</span>
                  <span>{visual_count} visuals</span>
                </div>
                <div class="book-actions">
                  <a href="{reader_href}">Read</a>
                  <a href="{pdf_href}">PDF</a>
                  <a href="{markdown_href}">Markdown</a>
                </div>
              </div>
            </article>
            """
        )
    if not cards:
        cards.append('<p class="empty">No project manuals have been exported yet.</p>')
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Project Yellowbrick</title>
  <style>
    :root {{
      --bg: #ede6d8;
      --ink: #241c13;
      --muted: #756a5b;
      --paper: #fffaf0;
      --line: #d9c8a8;
      --gold: #c89118;
      --green: #1f6b5d;
      font-family: Inter, system-ui, sans-serif;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      color: var(--ink);
      background:
        radial-gradient(circle at 20% 0%, rgba(200,145,24,0.18), transparent 34%),
        linear-gradient(120deg, #f4eddf, var(--bg));
    }}
    header {{
      padding: 34px clamp(18px, 5vw, 64px) 18px;
      border-bottom: 1px solid var(--line);
      background: rgba(255,250,240,0.74);
      position: sticky;
      top: 0;
      z-index: 2;
      backdrop-filter: blur(14px);
    }}
    .eyebrow {{
      color: var(--green);
      font-weight: 800;
      font-size: 12px;
      text-transform: uppercase;
      margin: 0 0 8px;
    }}
    h1 {{
      font-family: Georgia, "Times New Roman", serif;
      font-size: clamp(36px, 7vw, 74px);
      line-height: 0.96;
      margin: 0;
      letter-spacing: 0;
    }}
    .subtitle {{
      margin: 12px 0 0;
      color: var(--muted);
      max-width: 720px;
      font-size: 16px;
      line-height: 1.55;
    }}
    main {{
      padding: clamp(22px, 5vw, 64px);
    }}
    .shelf {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(330px, 1fr));
      gap: 18px;
      align-items: stretch;
    }}
    .book-card {{
      display: grid;
      grid-template-columns: 96px minmax(0, 1fr);
      gap: 18px;
      padding: 18px;
      background: rgba(255,250,240,0.82);
      border: 1px solid var(--line);
      border-radius: 10px;
      box-shadow: 0 18px 50px rgba(54,42,24,0.12);
    }}
    .cover {{
      display: grid;
      place-items: center;
      min-height: 136px;
      color: #fff8df;
      text-decoration: none;
      background: linear-gradient(145deg, #2e2419, #84600e 72%, #d39a1b);
      border-radius: 6px;
      box-shadow: inset -10px 0 18px rgba(0,0,0,0.28), 8px 10px 20px rgba(52,39,22,0.22);
    }}
    .cover span {{
      font-family: Georgia, "Times New Roman", serif;
      font-size: 28px;
      font-weight: 700;
    }}
    h2 {{
      font-size: 20px;
      line-height: 1.2;
      margin: 0 0 8px;
    }}
    h2 a {{
      color: var(--ink);
      text-decoration: none;
    }}
    .book-meta p {{
      color: var(--muted);
      font-size: 13px;
      line-height: 1.35;
      margin: 0 0 12px;
      overflow-wrap: anywhere;
    }}
    .book-stats {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      color: var(--green);
      font-size: 12px;
      font-weight: 700;
      margin-bottom: 14px;
    }}
    .book-actions {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }}
    .book-actions a {{
      color: var(--ink);
      text-decoration: none;
      border: 1px solid var(--line);
      background: #fffdf6;
      border-radius: 6px;
      padding: 7px 10px;
      font-size: 13px;
      font-weight: 700;
    }}
    .book-actions a:first-child {{
      background: var(--ink);
      color: #fff8df;
      border-color: var(--ink);
    }}
    .empty {{
      color: var(--muted);
      font-size: 18px;
    }}
    @media (max-width: 560px) {{
      .book-card {{
        grid-template-columns: 1fr;
      }}
      .cover {{
        min-height: 190px;
      }}
    }}
  </style>
</head>
<body>
  <header>
    <p class="eyebrow">Project Yellowbrick</p>
    <h1>Project Yellowbrick</h1>
    <p class="subtitle">Every exported project is saved here as a readable manual, browser book, PDF, and Markdown artifact.</p>
  </header>
  <main>
    <section class="shelf" aria-label="Project manuals">
      {"".join(cards)}
    </section>
  </main>
</body>
</html>
"""


def export_manual(raw_path: str, output_dir: str | None = None) -> ExportResult:
    target = project_path(raw_path)
    ensure_project(target)
    title = project_title(raw_path)
    visuals = load_visuals(raw_path)
    markdown = build_manual_markdown(raw_path)
    exports = project_path(output_dir) if output_dir else target / "yellowbrick-export"
    exports.mkdir(parents=True, exist_ok=True)

    base = slugify(title)
    manual_md = exports / f"{base}-manual.md"
    reader_html = exports / f"{base}-reader.html"
    manual_pdf = exports / f"{base}-manual.pdf"
    manifest_json = exports / "yellowbrick-manifest.json"

    manual_md.write_text(markdown, encoding="utf-8")
    reader_html.write_text(
        markdown_to_reader_html(
            markdown,
            title,
            visuals,
            pdf_href=manual_pdf.name,
        ),
        encoding="utf-8",
    )
    write_simple_pdf(manual_pdf, title, markdown, visuals)
    library_reader, library_pdf, library_index = save_to_library(
        title,
        target,
        manual_md,
        manual_pdf,
        len(visuals),
        markdown,
        visuals,
    )
    manifest_json.write_text(
        json.dumps(
            {
                "title": title,
                "project_path": str(target),
                "generated": today(),
                "manual_markdown": str(manual_md),
                "reader_html": str(reader_html),
                "manual_pdf": str(manual_pdf),
                "library_reader_html": str(library_reader),
                "library_manual_pdf": str(library_pdf),
                "library_index_html": str(library_index),
                "visual_count": len(visuals),
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return ExportResult(
        manual_md=manual_md,
        reader_html=reader_html,
        manual_pdf=manual_pdf,
        manifest_json=manifest_json,
        library_reader_html=library_reader,
        library_manual_pdf=library_pdf,
        library_index_html=library_index,
    )
