# Codebase Manual

This is the book of the codebase.

It explains the project code step by step, in reading order, so the creator can understand how the system works across files instead of only seeing isolated notes.

## How To Read This Codebase

Start here:

1. Read the system map.
2. Read the main execution flows.
3. Read each file chapter.
4. Read the change guide before editing.
5. Read cautions before changing shared behavior.

## Chapter Template

```md
## Chapter Title

Code area:
`path/to/file-or-module`

Why this chapter matters:

Where this fits in the system:

Reading order:
1. First thing to understand
2. Second thing to understand

Step-by-step walkthrough:
1. What happens first
2. What happens next
3. What the code returns or changes

Important code pieces:
- `name`: What it does and why it matters

How to safely change this area:

What to be careful with:

Creator takeaway:
```

## Chapter 1 - How Project Yellowbrick Is Organized

Code area:
`Products/Project Yellowbrick`

Why this chapter matters:
Before reading individual files, the creator needs a map of the codebase. Project Yellowbrick is small, but it has several surfaces: the command-line tool, the MCP server for AI agents, the shared framework engine, templates copied into projects, the browser reader, and generated library/manual output.

Where this fits in the system:
This chapter is the entry point for understanding the whole codebase. It tells you what each folder owns and where to go when you want to change behavior.

Reading order:
1. Start with `README.md` to understand the product promise.
2. Read `YELLOWBRICK.md` to understand the framework's own operating manual.
3. Read `AGENTS.md` to understand what AI agents are required to do.
4. Read `bin/yellowbrick.py` to understand how humans use the tool.
5. Read `bin/yellowbrick_mcp.py` to understand how AI agents use the tool.
6. Read `lib/yellowbrick_core.py` to understand the real implementation.
7. Read `web/reader.html` to understand the browser-book experience.
8. Read `templates/` to understand what gets installed into every project.

Step-by-step walkthrough:
1. A project starts with `yellowbrick init`, which copies required template artifacts into a target project.
2. As the AI builds, it records understanding in files such as `LEARNING_LOG.md`, `CODEBASE_MANUAL.md`, `CODE_EXPLANATIONS.md`, `DECISIONS.md`, `CHECKPOINTS.md`, and `VISUALS.json`.
3. When the creator wants a book, `yellowbrick export` reads those artifacts and composes one full manual.
4. The export creates Markdown, a browser reader, a PDF, and a manifest inside the project.
5. The export also copies the latest manual into `yellowbrick-library/manuals/<project>/`.
6. The library page at `yellowbrick-library/index.html` becomes the localhost bookshelf.

Important code pieces:
- `bin/yellowbrick.py`: Human-facing CLI commands.
- `bin/yellowbrick_mcp.py`: AI-facing MCP tools.
- `lib/yellowbrick_core.py`: Shared implementation used by both CLI and MCP.
- `web/reader.html`: Kindle-style reader template.
- `templates/`: Starter artifacts copied into projects.
- `yellowbrick-library/`: Generated local bookshelf and saved project manuals.
- `yellowbrick-export/`: Project-local generated manual output.

How to safely change this area:
Add new behavior in `lib/yellowbrick_core.py` first, then expose it through the CLI and MCP if humans and AI agents both need it. Update templates and docs at the same time so new projects inherit the behavior.

What to be careful with:
Do not change artifact names casually. Files like `CODEBASE_MANUAL.md`, `VISUALS.json`, and `YELLOWBRICK.md` are part of the framework contract. If those names change, initialized projects and MCP clients may stop working.

Creator takeaway:
Project Yellowbrick is not just a PDF generator. It is a loop: capture understanding during the build, turn that understanding into a project book, and save that book in a local library.

## Chapter 2 - The Core Engine

Code area:
`lib/yellowbrick_core.py`

Why this chapter matters:
This is the most important file in the framework. The CLI and MCP server are mostly interfaces. The core engine owns the actual behavior: initialization, status checks, learning entries, code chapters, decisions, checkpoints, visuals, exports, PDF creation, and the local library.

Where this fits in the system:
Every command eventually calls into this file. If Project Yellowbrick is the product, `yellowbrick_core.py` is the product engine.

Reading order:
1. Read the constants at the top: `FRAMEWORK_ROOT`, `TEMPLATES_DIR`, `WEB_TEMPLATE`, `LIBRARY_DIR`, and `REQUIRED_FILES`.
2. Read `init_project` and `project_status` to understand the project contract.
3. Read the append functions such as `add_learning_entry`, `add_codebase_chapter_entry`, and `add_decision_entry`.
4. Read `build_manual_markdown` to see how the book is assembled.
5. Read the HTML rendering functions.
6. Read the PDF rendering functions.
7. Read `save_to_library`, `write_library_index`, and `export_manual`.

Step-by-step walkthrough:
1. The file defines the list of required Yellowbrick artifacts in `REQUIRED_FILES`.
2. `init_project` copies those artifacts from `templates/` into a target project, keeping existing files unless forced.
3. `project_status` checks whether the target project has every required artifact.
4. The add functions append structured sections into the correct artifact. For example, `add_codebase_chapter_entry` writes a detailed chapter into `CODEBASE_MANUAL.md`.
5. `build_manual_markdown` reads the artifacts in a fixed order and combines them into one book-length Markdown manual.
6. `markdown_to_reader_html` turns that manual into a browser reading page using `web/reader.html`.
7. Visual functions convert structured data from `VISUALS.json` into SVG charts for the browser.
8. PDF functions write a dependency-free PDF using low-level PDF text, rectangle, and line commands.
9. `export_manual` writes project-local files, saves a library copy, writes manifests, and returns all generated paths.

Important code pieces:
- `REQUIRED_FILES`: Defines what every Yellowbrick project must contain.
- `add_codebase_chapter_entry`: Writes book-style code walkthrough chapters.
- `build_manual_markdown`: Composes the manual from all project artifacts.
- `markdown_to_reader_html`: Creates the browser-reader version.
- `write_simple_pdf`: Creates the PDF artifact without external dependencies.
- `save_to_library`: Copies the latest project book into the central local library.
- `render_library_html`: Builds the bookshelf homepage.
- `export_manual`: Coordinates the full export lifecycle.

How to safely change this area:
Make small changes around one responsibility at a time. If you add a new artifact, update `REQUIRED_FILES`, add a template, include it in `build_manual_markdown`, expose it through CLI/MCP if needed, and update docs.

What to be careful with:
This file is shared by both human commands and AI agent tools. A bug here affects every interface. Be especially careful with path handling, required file names, export paths, and PDF generation.

Creator takeaway:
The core engine is where captured understanding becomes a manual. It reads the project's Yellowbrick artifacts, builds the book, creates the reader, writes the PDF, and saves the result into the local Project Yellowbrick library.

## Chapter 3 - The Human Command Line

Code area:
`bin/yellowbrick.py`

Why this chapter matters:
This file is how a human or local automation uses Project Yellowbrick from the terminal. It turns framework behavior into commands that can be repeated in any project.

Where this fits in the system:
The CLI is a thin control panel over `yellowbrick_core.py`. It should not own business logic. It should parse arguments, call core functions, and print useful output.

Reading order:
1. Start at the imports and notice that the script adds `lib/` to `sys.path`.
2. Read each `cmd_*` function as a direct command handler.
3. Read `build_parser` to understand which commands exist and what arguments they accept.
4. Read `main` to see how errors are handled.

Step-by-step walkthrough:
1. The user runs a command such as `yellowbrick export`.
2. `argparse` parses the command and options.
3. `build_parser` maps that command to a handler like `cmd_export`.
4. The handler calls the appropriate function in `yellowbrick_core.py`.
5. The core function performs the actual work.
6. The handler prints the updated file or generated output paths.
7. If a `ValueError` occurs, `main` prints the message and exits with status code `1`.

Important code pieces:
- `cmd_init`: Installs Yellowbrick artifacts into a project.
- `cmd_learn`: Adds learning entries.
- `cmd_explain_code`: Adds shorter code explanations.
- `cmd_code_chapter`: Adds full step-by-step codebase manual chapters.
- `cmd_visual`: Adds chart or flow data to `VISUALS.json`.
- `cmd_export`: Generates the manual, reader, PDF, manifest, and library copy.
- `cmd_library`: Rebuilds the local bookshelf page.
- `build_parser`: Defines the CLI contract.

How to safely change this area:
Add command behavior by first adding a core function, then adding a small CLI wrapper. Keep command names stable when possible. If an argument accepts repeated values, say so in the help text.

What to be careful with:
Do not duplicate core behavior in the CLI. If the CLI and MCP server implement the same behavior separately, they will drift. The CLI should stay thin.

Creator takeaway:
The CLI is the human control surface. It lets a person or local script update the manual as the project grows, without hand-editing every artifact.

## Chapter 4 - The AI Agent MCP Server

Code area:
`bin/yellowbrick_mcp.py`

Why this chapter matters:
This file lets AI agents use Project Yellowbrick directly. Without this layer, the human must remember to update the manual. With MCP tools, the AI can record lessons, code chapters, decisions, checkpoints, visuals, and exports while it builds.

Where this fits in the system:
The MCP server is the AI-facing control surface over the same core engine used by the CLI.

Reading order:
1. Read `text_result` to see how tool responses are formatted.
2. Read each `tool_*` function to see how MCP calls map to core functions.
3. Read `TOOLS` and `TOOL_DEFINITIONS` to understand the advertised tool surface.
4. Read `handle` to understand JSON-RPC routing.
5. Read `read_messages` and `main` to understand stdio message handling.

Step-by-step walkthrough:
1. An AI client starts the MCP server as a subprocess.
2. The client sends an `initialize` JSON-RPC message.
3. The server replies with protocol capabilities and server info.
4. The client asks for `tools/list`.
5. The server returns tool schemas such as `yellowbrick_code_chapter`, `yellowbrick_explain_code`, and `yellowbrick_export_manual`.
6. The AI calls a tool with structured arguments.
7. `handle` routes that call to the matching function in `TOOLS`.
8. The tool function calls `yellowbrick_core.py`.
9. The server returns a JSON-RPC response with the updated path or generated files.

Important code pieces:
- `TOOL_DEFINITIONS`: The schema AI agents see.
- `TOOLS`: The routing table from tool name to Python function.
- `tool_code_chapter`: Adds book-style codebase chapters.
- `tool_explain_code`: Adds shorter code explanations.
- `tool_export_manual`: Generates the readable artifacts.
- `handle`: Routes JSON-RPC methods.
- `read_messages`: Supports stdio JSON-RPC messages.

How to safely change this area:
Whenever you add a new MCP tool, define a core function first, then add a `tool_*` wrapper, then add a schema in `TOOL_DEFINITIONS`, then add it to `TOOLS`.

What to be careful with:
Tool schemas are instructions to the AI. If the schema is vague, the AI will call it inconsistently. Required fields should be clear, and descriptions should say exactly what the tool is for.

Creator takeaway:
The MCP server is what makes Yellowbrick agent-native. It gives AI builders a formal way to create the project book while they write code.

## Chapter 5 - The Browser Reader And Local Library

Code area:
`web/reader.html` and `yellowbrick-library/`

Why this chapter matters:
The reader and library turn project documentation into a reading experience. This is the difference between a pile of markdown files and a local Project Yellowbrick book shelf.

Where this fits in the system:
`web/reader.html` is a template. `yellowbrick_core.py` injects generated manual content into it. `yellowbrick-library/` is generated output that stores the latest readable copy of every exported project.

Reading order:
1. Read the CSS variables in `reader.html` to understand the visual system.
2. Read the `.reader-top`, `.reader-shell`, `aside`, and `article` styles to understand layout.
3. Read the body placeholders such as `__YELLOWBRICK_CONTENT__`.
4. Read the script at the bottom to understand table of contents, theme, font size, print, and progress behavior.
5. Read `render_library_html` in `yellowbrick_core.py` to understand the bookshelf page.

Step-by-step walkthrough:
1. `export_manual` builds the full manual as Markdown.
2. `markdown_to_reader_html` converts that Markdown into HTML blocks.
3. The renderer appends SVG visuals when `VISUALS.json` has chart data.
4. The renderer injects the content into `web/reader.html`.
5. The generated reader page builds a table of contents from headings in the browser.
6. The reader stores font size and theme preferences in `localStorage`.
7. The progress bar updates as the creator scrolls.
8. The PDF link opens the saved PDF manual.
9. The library version includes a back link to `index.html`.
10. `write_library_index` builds the Project Yellowbrick shelf from saved project manifests.

Important code pieces:
- `__YELLOWBRICK_CONTENT__`: Placeholder where the generated manual goes.
- `__YELLOWBRICK_LIBRARY_HREF__`: Placeholder for the library back link.
- `__YELLOWBRICK_PDF_HREF__`: Placeholder for the PDF link.
- `reader-progress`: Scroll progress bar.
- `toc` script: Builds the table of contents.
- `render_library_html`: Builds the bookshelf homepage.
- `catalog.json`: Machine-readable list of saved project books.

How to safely change this area:
Visual polish is usually safe in CSS. Placeholder names must remain aligned with `markdown_to_reader_html`. If the file layout in `yellowbrick-library/` changes, update link generation in `save_to_library` and `render_library_html`.

What to be careful with:
The reader is generated as a standalone HTML file. Do not add dependencies that require a build step unless the framework intentionally moves from dependency-free local files to an app runtime.

Creator takeaway:
The reader is the book view. The library is the bookshelf. Together they make Project Yellowbrick feel like a local Kindle for codebases.

## Chapter 6 - Templates And Project Artifacts

Code area:
`templates/`

Why this chapter matters:
Templates define what every Yellowbrick-enabled project receives. They are the starter structure for the manual, decisions, learning log, codebase book, code explanations, checkpoints, and visuals.

Where this fits in the system:
`init_project` copies these files into a target project. Once copied, the target project owns its own versions.

Reading order:
1. Read `YELLOWBRICK.project.md` first because it is the project-level manual.
2. Read `CODEBASE_MANUAL.md` because it defines the full codebase book.
3. Read `CODE_EXPLANATIONS.md` for smaller code explanation entries.
4. Read `LEARNING_LOG.md` for build-time teaching.
5. Read `DECISIONS.md` for technical choices.
6. Read `CHECKPOINTS.md` for human approval gates.
7. Read `VISUALS.json` for chart data structure.

Step-by-step walkthrough:
1. A new project runs `yellowbrick init`.
2. The framework checks `REQUIRED_FILES`.
3. For each required file, it copies the matching template if the project does not already have it.
4. The AI and human fill those files during the build.
5. Export reads the filled files and turns them into a complete manual.

Important code pieces:
- `templates/YELLOWBRICK.project.md`: Project manual starter.
- `templates/CODEBASE_MANUAL.md`: Full book starter.
- `templates/CODE_EXPLANATIONS.md`: Focused code explanation starter.
- `templates/LEARNING_LOG.md`: Teaching log starter.
- `templates/DECISIONS.md`: Technical decision starter.
- `templates/CHECKPOINTS.md`: Approval checkpoint starter.
- `templates/VISUALS.json`: Structured visual data starter.

How to safely change this area:
Improve templates by making them clearer, not heavier. If a template becomes too long, agents may avoid maintaining it. The goal is enough structure to guide good explanations.

What to be careful with:
Templates affect every new project. Avoid adding fields that sound good but do not help the creator understand or operate the system.

Creator takeaway:
Templates are the blank pages of the project book. They tell the AI what kind of understanding must be captured while building.

## Chapter 7 - Actual Code Lines That Connect The System

Code area:
`lib/yellowbrick_core.py`, `bin/yellowbrick.py`, `bin/yellowbrick_mcp.py`, and `web/reader.html`

Why this chapter matters:
The earlier chapters explain what the system does. This chapter shows the actual code lines that make the system work and how those lines connect to each other.

Where this fits in the system:
This is the implementation walkthrough. It traces the path from required project artifacts, to command execution, to MCP agent calls, to manual generation, to browser reader, to PDF, to the local Project Yellowbrick library.

Reading order:
1. Start with the required artifact list.
2. Read the codebase chapter writer.
3. Read the manual composer.
4. Read the browser reader converter.
5. Read the PDF writer.
6. Read the library saver.
7. Read the export coordinator.
8. Read the CLI command wiring.
9. Read the MCP tool wiring.
10. Read the reader template placeholders.

Step-by-step walkthrough:
1. `REQUIRED_FILES` defines what every Yellowbrick project must contain.
2. `init_project` uses that list to install missing artifacts into a project.
3. `add_codebase_chapter_entry` writes book-style code walkthrough chapters into `CODEBASE_MANUAL.md`.
4. `build_manual_markdown` pulls `CODEBASE_MANUAL.md` into the full generated manual.
5. `markdown_to_reader_html` converts the manual into the browser book.
6. `write_simple_pdf` converts the same manual into a PDF.
7. `save_to_library` saves a copy into the central local library.
8. `export_manual` coordinates the whole export.
9. `bin/yellowbrick.py` exposes this flow to humans.
10. `bin/yellowbrick_mcp.py` exposes the same flow to AI agents.
11. `web/reader.html` supplies the visible reader shell with library and PDF links.

Important code pieces:
- `REQUIRED_FILES`: The contract for every Yellowbrick-enabled project.
- `add_codebase_chapter_entry`: Writes the detailed codebase book chapters.
- `build_manual_markdown`: Pulls every artifact into one manual.
- `markdown_to_reader_html`: Converts manual text into a browser reader.
- `write_simple_pdf`: Creates the PDF book.
- `save_to_library`: Stores the project in the local bookshelf.
- `export_manual`: Connects all outputs.
- `cmd_code_chapter`: Human-facing command for adding chapters.
- `tool_code_chapter`: AI-facing MCP tool for adding chapters.
- `reader.html` placeholders: Connect generated content to the screen.

Code excerpts:
`lib/yellowbrick_core.py:22`

```python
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
```

These lines are the project contract. If a project has these files, Yellowbrick has enough structure to create a manual, explain the code, track decisions, render visuals, and enforce human checkpoints.

`lib/yellowbrick_core.py:220`

```python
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
```

This function is the entry point for writing book chapters. The important addition is `excerpts`, because that is how the manual can carry actual code snippets instead of only conceptual explanation.

`lib/yellowbrick_core.py:247`

```python
Reading order:
{numbered_list(reading_order or [])}

Step-by-step walkthrough:
{numbered_list(steps or [])}

Important code pieces:
{bullet_list(important_pieces or [])}

Code excerpts:
{("\n\n".join(excerpts or []) if excerpts else "TBD")}
```

These lines define the chapter shape. They force the AI to explain the code in reading order, walk through it step by step, name the important pieces, and include the actual code excerpts.

`lib/yellowbrick_core.py:450`

```python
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
```

This is where the book is assembled. The important line is `("Codebase Manual", read_optional(target / "CODEBASE_MANUAL.md"))`. That line is what puts the detailed codebase book into the generated manual and PDF.

`lib/yellowbrick_core.py:534`

```python
def markdown_to_reader_html(
    markdown: str,
    title: str,
    visuals: list[dict[str, Any]] | None = None,
    library_href: str = "",
    pdf_href: str = "manual.pdf",
) -> str:
    blocks = markdown_to_blocks(markdown)
    content: list[str] = []
```

This function starts the browser-reader conversion. It takes the same manual markdown that goes into the PDF and turns it into the on-screen book.

`lib/yellowbrick_core.py:551`

```python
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
```

This is why actual code excerpts show on screen. When the parser sees a fenced code block, it becomes `<pre><code>...</code></pre>` in the reader.

`lib/yellowbrick_core.py:888`

```python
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
```

This is the PDF writing path. It takes the same manual markdown, wraps it into lines, groups those lines into pages, and later writes those pages into a PDF file.

`lib/yellowbrick_core.py:912`

```python
for page_number, page_lines in enumerate(pages, start=1):
    text_commands = ["BT", "/F1 11 Tf", "72 760 Td", "14 TL"]
    for index, line in enumerate(page_lines):
        if index:
            text_commands.append("T*")
        text_commands.append(f"({pdf_escape(line)}) Tj")
```

These lines are where text enters the PDF. Code excerpts are part of the markdown text, so they are included in `page_lines` and written into the PDF just like the rest of the manual.

`lib/yellowbrick_core.py:973`

```python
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
```

This function creates the local bookshelf destination for the project. It turns the project title into a slug and creates `yellowbrick-library/manuals/<project>/`.

`lib/yellowbrick_core.py:991`

```python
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
```

These lines save the generated book into the local Project Yellowbrick library. The Markdown manual is copied, the reader HTML is generated for the library, and the PDF is copied as `manual.pdf`.

`lib/yellowbrick_core.py:1247`

```python
def export_manual(raw_path: str, output_dir: str | None = None) -> ExportResult:
    target = project_path(raw_path)
    ensure_project(target)
    title = project_title(raw_path)
    visuals = load_visuals(raw_path)
    markdown = build_manual_markdown(raw_path)
    exports = project_path(output_dir) if output_dir else target / "yellowbrick-export"
    exports.mkdir(parents=True, exist_ok=True)
```

This is the main export pipeline. It finds the project, loads visuals, builds the manual markdown, and creates the project-local export directory.

`lib/yellowbrick_core.py:1262`

```python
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
```

These lines create the three primary project-local artifacts: Markdown, browser-reader HTML, and PDF. This is where the codebase manual with actual code excerpts becomes readable and portable.

`lib/yellowbrick_core.py:1273`

```python
library_reader, library_pdf, library_index = save_to_library(
    title,
    target,
    manual_md,
    manual_pdf,
    len(visuals),
    markdown,
    visuals,
)
```

This connects export to the local library. After creating the project-local files, Yellowbrick saves a copy into the central bookshelf.

`bin/yellowbrick.py:76`

```python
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
```

This is the human-facing command handler for adding codebase chapters. The key connection is that CLI arguments are passed directly into `core.add_codebase_chapter_entry`.

`bin/yellowbrick.py:217`

```python
chapter_parser = subparsers.add_parser("code-chapter", help="Append a step-by-step codebase manual chapter.")
chapter_parser.add_argument("title", help="Chapter title.")
chapter_parser.add_argument("--code-area", required=True, help="File, module, subsystem, or flow being explained.")
chapter_parser.add_argument("--reading-order", action="append", help="Reading-order item. Repeat for ordered items.")
chapter_parser.add_argument("--step", action="append", help="Walkthrough step. Repeat for ordered steps.")
chapter_parser.add_argument("--piece", action="append", help="Important code piece. Can be repeated or comma-separated.")
chapter_parser.add_argument("--excerpt", action="append", help="Actual code excerpt with path/line label. Repeat for multiple excerpts.")
```

These lines define the command interface. The `--excerpt` option is what lets a human or AI include the actual code lines in the manual.

`bin/yellowbrick_mcp.py:72`

```python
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
```

This is the AI-facing version of the same feature. An AI agent can call `yellowbrick_code_chapter` and provide excerpts, and Yellowbrick writes those excerpts into the codebase book.

`bin/yellowbrick_mcp.py:157`

```python
TOOLS: dict[str, Callable[[dict[str, Any]], dict[str, Any]]] = {
    "yellowbrick_init_project": tool_init_project,
    "yellowbrick_status": tool_status,
    "yellowbrick_add_learning": tool_add_learning,
    "yellowbrick_explain_code": tool_explain_code,
    "yellowbrick_code_chapter": tool_code_chapter,
    "yellowbrick_add_decision": tool_add_decision,
```

This routing table connects the tool name an AI sees to the Python function that executes it. The important line is `"yellowbrick_code_chapter": tool_code_chapter`.

`web/reader.html:374`

```html
<div class="reader-progress" id="reader-progress"></div>
<header class="reader-top">
  <a class="library-link" href="__YELLOWBRICK_LIBRARY_HREF__">Library</a>
  <div class="reader-title">__YELLOWBRICK_TITLE__</div>
  <a class="pdf-link" href="__YELLOWBRICK_PDF_HREF__">PDF</a>
</header>
```

These placeholders connect generated data to the screen. `markdown_to_reader_html` replaces the title, library link, PDF link, and content, creating the local book view.

How to safely change this area:
When adding a new manual capability, follow the same chain: add a template artifact if needed, add a core function, include it in `build_manual_markdown`, expose it through CLI, expose it through MCP, update the reader/export if needed, and then add a codebase chapter with actual excerpts.

What to be careful with:
The manual and PDF are generated from markdown. If code excerpts are too large, the PDF can become hard to read. Prefer focused excerpts that show the actual connection points, then explain what each excerpt does.

Creator takeaway:
These are the actual lines that make Yellowbrick work. The framework contract starts in `REQUIRED_FILES`, chapters are written through `add_codebase_chapter_entry`, the book is assembled by `build_manual_markdown`, exported by `export_manual`, displayed by `reader.html`, saved as a PDF by `write_simple_pdf`, and exposed to AI agents through `yellowbrick_code_chapter`.
