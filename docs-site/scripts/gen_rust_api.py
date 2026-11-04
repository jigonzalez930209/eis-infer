#!/usr/bin/env python3
"""Generate the Rust API pages from the crates' public re-exports.

For `eis-core`, `eis-fit` and `eis-pipeline` the script reads the `pub use`
items of `src/lib.rs` (the crate's public surface), finds each item's
definition in the crate source, and writes its doc comment and signature:
functions with their full signature, structs with their public fields, enums
with their variants, constants with their value. The pages are generated, so
they follow the code; they are an index of the public surface, not a
replacement for `cargo doc`.
"""

from __future__ import annotations

import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE.parent
CRATES = {
    "eis-core": "Spectra, ingestion, the circuit language, impedance and canonical signatures.",
    "eis-fit": "Quality control, Lin-KK, DRT, fitting, certification, ranking, uncertainty and decisions.",
    "eis-pipeline": "The analysis pipeline, candidate generation, multiseed consensus, reports and the CLI.",
}


def reexports(lib: str) -> list[tuple[str, str]]:
    """(module path, item) for every `pub use` of the crate root."""
    items = []
    for match in re.finditer(r"pub use ([\w:]+)::\{([^}]*)\};|pub use ([\w:]+)::(\w+);", lib):
        if match.group(1):
            for name in re.split(r"[,\s]+", match.group(2)):
                if name:
                    items.append((match.group(1), name))
        else:
            items.append((match.group(3), match.group(4)))
    return items


def module_files(src: Path, module: str) -> list[Path]:
    """Source files of a module path, with its submodules (search scope)."""
    base = src.joinpath(*module.split("::"))
    files = []
    if base.with_suffix(".rs").is_file():
        files.append(base.with_suffix(".rs"))
    if base.is_dir():
        files += sorted(base.rglob("*.rs"))
    return [f for f in files if "tests" not in f.name]


def doc_before(lines: list[str], index: int) -> str:
    """The `///` doc comment above line `index`, skipping attributes."""
    docs: list[str] = []
    i = index - 1
    while i >= 0:
        stripped = lines[i].strip()
        if stripped.startswith("#["):
            i -= 1
            continue
        if stripped.startswith("///"):
            docs.append(stripped[3:].removeprefix(" "))
            i -= 1
            continue
        break
    return "\n".join(reversed(docs)).strip()


def block_until(lines: list[str], index: int, stop: str) -> str:
    text = []
    for line in lines[index:]:
        text.append(line.rstrip())
        if stop in line:
            break
    return "\n".join(text)


def markdown(doc: str) -> str:
    """Rustdoc to page markdown: section headings become bold labels (they
    must not outrank the item heading) and intra-doc links become code."""
    out = []
    fenced = False
    for line in doc.splitlines():
        if line.startswith("```"):
            fenced = not fenced
            out.append("```text" if fenced and line.strip() == "```" else line)
            continue
        if not fenced:
            heading = re.match(r"^#+ (.*)$", line)
            if heading:
                line = f"**{heading.group(1)}**"
            line = re.sub(r"\[(`[^`]+`)\](?!\()", r"\1", line)
        out.append(line)
    return "\n".join(out)


def first_paragraph(doc: str) -> str:
    return doc.split("\n\n", 1)[0].replace("\n", " ").strip()


def find(item: str, files: list[Path]) -> dict | None:
    pattern = re.compile(rf"^\s*pub (?:const )?(fn|struct|enum|const|type|trait) {re.escape(item)}\b")
    for path in files:
        lines = path.read_text().splitlines()
        for index, line in enumerate(lines):
            match = pattern.match(line)
            if not match:
                continue
            kind = match.group(1)
            doc = doc_before(lines, index)
            if kind == "fn":
                signature = block_until(lines, index, "{").rsplit("{", 1)[0].rstrip()
                signature = re.sub(r"\s*where\s*$", "", signature)
                body = None
            elif kind in ("struct", "enum", "trait"):
                signature = block_until(lines, index, "{" if "{" in line or not line.rstrip().endswith(";") else ";")
                body = members(lines, index, kind)
            else:
                signature = block_until(lines, index, ";")
                body = None
            return {"kind": kind, "doc": doc, "signature": signature.strip(), "body": body,
                    "file": path.relative_to(ROOT).as_posix(), "line": index + 1}
    return None


def members(lines: list[str], index: int, kind: str) -> list[tuple[str, str]]:
    """Public fields of a struct or variants of an enum, with their first doc line."""
    if not lines[index].rstrip().endswith("{"):
        return []
    out: list[tuple[str, str]] = []
    depth = 0
    for j in range(index, len(lines)):
        depth += lines[j].count("{") - lines[j].count("}")
        if j > index and depth <= 0:
            break
        if j == index or depth != 1:
            continue
        stripped = lines[j].strip()
        if kind == "struct":
            field = re.match(r"pub (\w+): (.+),$", stripped)
            if field:
                out.append((f"{field.group(1)}: {field.group(2)}", first_paragraph(doc_before(lines, j))))
        elif kind == "enum":
            variant = re.match(r"([A-Z]\w*)\b", stripped)
            if variant and not stripped.startswith("//"):
                out.append((variant.group(1), first_paragraph(doc_before(lines, j))))
    return out


def render(crate: str, summary: str) -> str:
    src = ROOT / "crates" / crate / "src"
    lib = (src / "lib.rs").read_text()
    entries = []
    for module, item in reexports(lib):
        found = find(item, module_files(src, module))
        if found:
            entries.append((module, item, found))
    rust_name = crate.replace("-", "_")
    groups = {"fn": "Functions", "struct": "Structs", "enum": "Enums", "trait": "Traits", "type": "Types", "const": "Constants"}
    lines = [
        f"# {crate}",
        "",
        "<!-- Generated by docs-site/scripts/gen_rust_api.py from the crate source; do not edit. -->",
        "",
        summary,
        "",
        "```toml",
        "[dependencies]",
        f'{crate} = {{ git = "https://github.com/jigonzalez930209/eis-infer" }}',
        "```",
        "",
        f"The items below are re-exported at the crate root (`use {rust_name}::…`).",
        "",
    ]
    for kind, title in groups.items():
        chosen = [e for e in entries if e[2]["kind"] == kind]
        if not chosen:
            continue
        lines += [f"## {title}", ""]
        for module, item, found in chosen:
            lines += [f"### `{item}`", ""]
            if found["doc"]:
                lines += [markdown(found["doc"]), ""]
            if kind in ("fn", "const", "type"):
                lines += ["```rust", found["signature"], "```", ""]
            if found["body"]:
                header = "field" if kind == "struct" else "variant"
                lines += [f"| {header} | description |", "| --- | --- |"]
                lines += [f"| `{name}` | {desc.replace('|', '\\|')} |" for name, desc in found["body"]]
                lines.append("")
            lines += [f"<small>`{rust_name}::{module}` · `{found['file']}:{found['line']}`</small>", ""]
    return "\n".join(lines)


def main() -> int:
    out = SITE / "api" / "rust"
    out.mkdir(parents=True, exist_ok=True)
    for crate, summary in CRATES.items():
        text = render(crate, summary)
        (out / f"{crate}.md").write_text(text, encoding="utf-8")
        print(f"wrote api/rust/{crate}.md ({text.count('### ')} items)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
