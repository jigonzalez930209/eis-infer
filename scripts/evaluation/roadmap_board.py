#!/usr/bin/env python3
"""Generate the master board for the JES EIS roadmap.

The roadmap is the source of structure; this script assigns one stable
``JES-XXXX`` identifier to every numbered task, records its priority,
owner, reviewer, dependency and evidence, and exports:

- ``registry/tasks.json``: full hierarchy, including every subtask;
- ``registry/project_board_export.csv``: one row per task;
- ``registry/BOARD.md``: human-readable board.

Status changes live in ``registry/status.json`` and are merged at render
time. The generator never edits that file.

Run from the repository root:

    python3 scripts/evaluation/roadmap_board.py
    python3 scripts/evaluation/roadmap_board.py --check
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
ROADMAP = (
    ROOT
    / "docs"
    / "archive"
    / "roadmaps"
    / "2026-10-28"
    / "roadmap_maestro_JES_EIS_Rust_ultradetallado.md"
)
REGISTRY = ROOT / "paper-evaluation" / "registry"
STATUS_FILE = REGISTRY / "status.json"

STATUSES = (
    "Backlog",
    "Ready",
    "In progress",
    "Blocked",
    "Review",
    "Validation",
    "Done",
)
PRIORITIES = ("P0", "P1", "P2", "P3")
DEFAULT_OWNER = "José Iván González"

# Reviewer role by group. Names are intentionally left to the PI: the board
# must not invent a human reviewer.
REVIEWER_ROLE_BY_GROUP = {
    0: "project",
    1: "rust",
    2: "statistics",
    3: "rust",
    4: "rust",
    5: "rust",
    6: "statistics",
    7: "rust",
    8: "statistics",
    9: "statistics",
    10: "statistics",
    11: "statistics",
    12: "statistics",
    13: "rust",
    14: "external",
    15: "statistics",
    16: "statistics",
    17: "electrochemistry",
    18: "statistics",
    19: "electrochemistry",
    20: "electrochemistry",
    21: "reproducibility",
    22: "rust",
    23: "electrochemistry",
    24: "electrochemistry",
    25: "project",
    26: "reproducibility",
}


def default_reviewers() -> dict:
    """Return the reviewer-role table used when no file is present."""
    return {
        "schema_version": 1,
        "roles": {
            "project": {"label": "PI / project reviewer", "assignee": None},
            "rust": {"label": "Rust and numerics reviewer", "assignee": None},
            "statistics": {
                "label": "statistics and denominators reviewer",
                "assignee": None,
            },
            "electrochemistry": {
                "label": "electrochemistry reviewer",
                "assignee": None,
            },
            "external": {
                "label": "external tools reviewer",
                "assignee": None,
            },
            "reproducibility": {
                "label": "external reproducibility reviewer",
                "assignee": None,
            },
        },
    }


def load_reviewers() -> dict:
    """Load the reviewer table; an unassigned role stays TBD."""
    path = REGISTRY / "reviewers.json"
    if not path.is_file():
        return default_reviewers()
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload.get("schema_version") != 1:
        raise ValueError(f"unsupported reviewer schema in {path}")
    return payload


def reviewer_label(group: int, reviewers: dict) -> str:
    """Resolve a group to a named reviewer or an explicit TBD role."""
    role = REVIEWER_ROLE_BY_GROUP.get(group, "project")
    entry = reviewers["roles"].get(role, {"label": role, "assignee": None})
    assignee = entry.get("assignee")
    return assignee or f"TBD — {entry['label']}"


@dataclass
class Subtask:
    """One checklist item inside a numbered task."""

    number: int
    text: str
    status: str = "Backlog"
    evidence: list[str] = field(default_factory=list)
    note: str = ""


@dataclass
class Task:
    """One numbered roadmap task with its stable identifier."""

    identifier: str
    group: int
    group_title: str
    priority: str
    number: int
    title: str
    owner: str = DEFAULT_OWNER
    reviewer: str = ""
    status: str = "Backlog"
    target_date: str = "TBD"
    dependencies: list[str] = field(default_factory=list)
    evidence: list[str] = field(default_factory=list)
    notes: str = ""
    subtasks: list[Subtask] = field(default_factory=list)


def parse_roadmap(path: Path, reviewers: dict) -> list[Task]:
    """Parse groups, numbered tasks and checklist subtasks from the roadmap."""
    lines = path.read_text(encoding="utf-8").splitlines()
    groups: list[dict] = []
    current_group: dict | None = None
    current_task: Task | None = None
    task_counter = 0
    for line in lines:
        group_match = re.match(r"# GRUPO (\d+) — (.+)", line)
        if group_match:
            current_group = {
                "id": int(group_match.group(1)),
                "title": group_match.group(2).strip(),
                "priority": "P0",
            }
            groups.append(current_group)
            current_task = None
            continue
        if line.startswith("# "):
            # A top-level section after the groups (sequence, templates,
            # folder layout) closes the current task and group.
            current_group = None
            current_task = None
            continue
        if line.startswith("## "):
            # Deliverables, acceptance criteria and risks are not subtasks.
            current_task = None
            continue
        priority_match = re.match(r"\*\*Prioridad:\*\* (P\d)", line)
        if priority_match and current_group is not None:
            current_group["priority"] = priority_match.group(1)
            continue
        task_match = re.match(r"### (\d+)\. (.+)", line)
        if task_match and current_group is not None:
            task_counter += 1
            current_task = Task(
                identifier=f"JES-{task_counter:04d}",
                group=current_group["id"],
                group_title=current_group["title"],
                priority=current_group["priority"],
                number=int(task_match.group(1)),
                title=task_match.group(2).strip(),
                reviewer=reviewer_label(current_group["id"], reviewers),
            )
            groups[-1].setdefault("tasks", []).append(current_task)
            continue
        subtask_match = re.match(r"- \[ \] (.+)", line)
        if subtask_match and current_task is not None:
            current_task.subtasks.append(
                Subtask(
                    number=len(current_task.subtasks) + 1,
                    text=subtask_match.group(1).strip(),
                )
            )
    tasks = [
        task
        for group in groups
        for task in group.get("tasks", [])
    ]
    if not tasks:
        raise ValueError(f"no numbered tasks found in {path}")
    return tasks


def load_status(path: Path) -> dict:
    """Load the manual status overlay, or return an empty overlay."""
    if not path.is_file():
        return {"tasks": {}}
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload.get("schema_version") != 1:
        raise ValueError(f"unsupported status schema in {path}")
    return payload


def apply_status(tasks: list[Task], overlay: dict) -> None:
    """Merge manual status, evidence and subtask marks into the tasks."""
    entries = overlay.get("tasks", {})
    known = {task.identifier for task in tasks}
    unknown = sorted(set(entries) - known)
    if unknown:
        raise ValueError(f"status overlay refers to unknown tasks: {unknown}")
    for task in tasks:
        entry = entries.get(task.identifier)
        if not entry:
            continue
        status = entry.get("status", task.status)
        if status not in STATUSES:
            raise ValueError(f"{task.identifier}: invalid status {status!r}")
        task.status = status
        task.target_date = entry.get("target_date", task.target_date)
        task.notes = entry.get("notes", task.notes)
        task.evidence.extend(entry.get("evidence", []))
        done = {int(number) for number in entry.get("subtasks_done", [])}
        for subtask in task.subtasks:
            subtask.status = "Done" if subtask.number in done else "Backlog"
            subtask.evidence = list(entry.get("subtask_evidence", {}).get(
                str(subtask.number), []
            ))
            subtask.note = entry.get("subtask_notes", {}).get(
                str(subtask.number), ""
            )


def assign_dependencies(tasks: list[Task]) -> None:
    """Chain tasks in document order unless the overlay supplies otherwise."""
    previous: Task | None = None
    for task in tasks:
        task.dependencies = [previous.identifier] if previous else []
        previous = task


def apply_dependency_overrides(tasks: list[Task], overlay: dict) -> None:
    """Allow the status overlay to declare explicit dependencies."""
    entries = overlay.get("tasks", {})
    by_id = {task.identifier: task for task in tasks}
    for identifier, entry in entries.items():
        if "dependencies" in entry:
            dependencies = list(entry["dependencies"])
            missing = [dep for dep in dependencies if dep not in by_id]
            if missing:
                raise ValueError(f"{identifier}: unknown dependencies {missing}")
            by_id[identifier].dependencies = dependencies


def source_digest(path: Path) -> str:
    """SHA-256 of the roadmap text, used to detect stale exports."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def task_payload(task: Task) -> dict:
    """JSON representation of one task."""
    return {
        "id": task.identifier,
        "group": task.group,
        "group_title": task.group_title,
        "priority": task.priority,
        "number": task.number,
        "title": task.title,
        "owner": task.owner,
        "reviewer": task.reviewer,
        "status": task.status,
        "target_date": task.target_date,
        "dependencies": task.dependencies,
        "evidence": task.evidence,
        "notes": task.notes,
        "subtasks": [
            {
                "number": subtask.number,
                "text": subtask.text,
                "status": subtask.status,
                "evidence": subtask.evidence,
                "note": subtask.note,
            }
            for subtask in task.subtasks
        ],
    }


def board_payload(tasks: list[Task], digest: str) -> dict:
    """Full machine-readable task board."""
    groups = []
    for task in tasks:
        if not groups or groups[-1]["id"] != task.group:
            groups.append(
                {
                    "id": task.group,
                    "title": task.group_title,
                    "priority": task.priority,
                    "tasks": [],
                }
            )
        groups[-1]["tasks"].append(task.identifier)
    counts = {status: 0 for status in STATUSES}
    for task in tasks:
        counts[task.status] += 1
    return {
        "schema_version": 1,
        "source": "docs/archive/roadmaps/2026-10-28/roadmap_maestro_JES_EIS_Rust_ultradetallado.md",
        "source_sha256": digest,
        "owner": DEFAULT_OWNER,
        "groups": groups,
        "counts": counts,
        "tasks": [task_payload(task) for task in tasks],
    }


def render_csv(tasks: list[Task]) -> str:
    """Render one board row per numbered task."""
    buffer = io.StringIO()
    fields = (
        "id",
        "group_id",
        "group",
        "priority",
        "task_number",
        "title",
        "status",
        "owner",
        "reviewer",
        "target_date",
        "dependencies",
        "evidence",
        "subtasks_total",
        "subtasks_done",
        "notes",
    )
    writer = csv.DictWriter(buffer, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    for task in tasks:
        writer.writerow(
            {
                "id": task.identifier,
                "group_id": task.group,
                "group": task.group_title,
                "priority": task.priority,
                "task_number": task.number,
                "title": task.title,
                "status": task.status,
                "owner": task.owner,
                "reviewer": task.reviewer,
                "target_date": task.target_date,
                "dependencies": " ".join(task.dependencies),
                "evidence": " | ".join(task.evidence),
                "subtasks_total": len(task.subtasks),
                "subtasks_done": sum(
                    1 for subtask in task.subtasks if subtask.status == "Done"
                ),
                "notes": task.notes,
            }
        )
    return buffer.getvalue()


def render_board(tasks: list[Task], digest: str) -> str:
    """Render the human-readable board."""
    counts = {status: 0 for status in STATUSES}
    for task in tasks:
        counts[task.status] += 1
    lines = [
        "# JES EIS — master roadmap board",
        "",
        "> Generated from `docs/archive/roadmaps/2026-10-28/roadmap_maestro_JES_EIS_Rust_ultradetallado.md`.",
        "> Status changes live in `paper-evaluation/registry/status.json`;",
        "> this file is regenerated and must not be edited by hand.",
        "",
        f"- **Roadmap SHA-256:** `{digest}`",
        f"- **Tasks:** {len(tasks)}",
        f"- **Subtasks:** {sum(len(task.subtasks) for task in tasks)}",
        f"- **Owner:** {DEFAULT_OWNER}",
        "- **Status columns:** " + ", ".join(STATUSES),
        "",
        "## Status summary",
        "",
        "| status | tasks |",
        "| --- | ---: |",
    ]
    for status in STATUSES:
        lines.append(f"| {status} | {counts[status]} |")
    lines += [
        "",
        "## Board",
        "",
        "| ID | priority | group | task | status | reviewer |",
        "| --- | --- | ---: | --- | --- | --- |",
    ]
    for task in tasks:
        lines.append(
            f"| {task.identifier} | {task.priority} | {task.group} | "
            f"{task.number}. {task.title} | {task.status} | {task.reviewer} |"
        )
    lines += [
        "",
        "## Update protocol",
        "",
        "1. Edit `paper-evaluation/registry/status.json`.",
        "2. Run `python3 scripts/evaluation/roadmap_board.py`.",
        "3. Run `python3 scripts/evaluation/roadmap_board.py --check`.",
        "4. Add the evidence path and the scientific-changelog entry.",
        "",
        "A task without a `JES-XXXX` identifier is not a scientific task and",
        "must not enter the board.",
        "",
    ]
    return "\n".join(lines)


def write_outputs(outputs: dict[Path, str]) -> None:
    """Write every generated file, creating parents as needed."""
    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--roadmap",
        type=Path,
        default=ROADMAP,
        help="roadmap Markdown file (default: %(default)s)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify that the generated files are current",
    )
    args = parser.parse_args()
    roadmap = args.roadmap if args.roadmap.is_absolute() else ROOT / args.roadmap
    if not roadmap.is_file():
        print(f"missing roadmap: {roadmap}", file=sys.stderr)
        return 2
    tasks = parse_roadmap(roadmap, load_reviewers())
    overlay = load_status(STATUS_FILE)
    assign_dependencies(tasks)
    apply_dependency_overrides(tasks, overlay)
    apply_status(tasks, overlay)
    digest = source_digest(roadmap)
    payload = board_payload(tasks, digest)
    outputs = {
        REGISTRY / "tasks.json": json.dumps(payload, indent=2, ensure_ascii=False)
        + "\n",
        REGISTRY / "project_board_export.csv": render_csv(tasks),
        REGISTRY / "BOARD.md": render_board(tasks, digest),
    }
    if args.check:
        stale = [
            str(path)
            for path, content in outputs.items()
            if not path.is_file() or path.read_text(encoding="utf-8") != content
        ]
        if stale:
            print("stale board files: " + ", ".join(stale), file=sys.stderr)
            return 1
        print(f"current: {len(tasks)} tasks, {sum(len(t.subtasks) for t in tasks)} subtasks")
        return 0
    write_outputs(outputs)
    print(
        f"wrote {len(tasks)} tasks, "
        f"{sum(len(task.subtasks) for task in tasks)} subtasks"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
