#!/usr/bin/env python3
"""
Checkpoint State Machine for AutoTeach Pipeline
> AutoTeach 流水线检查点状态机

Ensures every step is tracked, resumable, and verifiable.
> 确保每一步都被追踪、可续传、可验证。

Usage:
  python checkpoint.py init <source_file> <language> <project_dir>
  python checkpoint.py update <source_file> <step> [--status completed|failed|skipped]
  python checkpoint.py status <source_file>
  python checkpoint.py resume <source_file>
  python checkpoint.py list <project_dir>
  python checkpoint.py clean <project_dir> [--days 7]
"""

import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional


STEPS = [
    {"id": 1, "name": "read_file",      "desc": "Read file + Check DB"},
    {"id": 2, "name": "analyze",         "desc": "Analyze + Flowchart + Concept Map + Annotate"},
    {"id": 3, "name": "write_annotations","desc": "Write annotations to source file"},
    {"id": 4, "name": "mini_quiz",       "desc": "Embedded mini quiz (3 questions)"},
    {"id": 5, "name": "error_or_change", "desc": "Error analysis or code change analysis"},
    {"id": 6, "name": "save_db",         "desc": "Save to education DB (MANDATORY)"},
    {"id": 7, "name": "suggest_next",    "desc": "Suggest next step"},
]

STEP_MAP = {s["id"]: s["name"] for s in STEPS}
STEP_NAMES = {s["name"]: s["id"] for s in STEPS}


def _checkpoint_dir(project_dir: str) -> Path:
    return Path(project_dir) / ".trae" / "checkpoints"


def _checkpoint_file(source_file: str, project_dir: str) -> Path:
    safe_name = Path(source_file).stem.replace(" ", "_")
    return _checkpoint_dir(project_dir) / f"{safe_name}.json"


def init_checkpoint(source_file: str, language: str, project_dir: str) -> dict:
    cp_file = _checkpoint_file(source_file, project_dir)
    cp_file.parent.mkdir(parents=True, exist_ok=True)

    checkpoint = {
        "source_file": str(source_file),
        "language": language,
        "project_dir": str(project_dir),
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat(),
        "current_step": 1,
        "steps": {},
        "status": "in_progress",
        "errors": []
    }

    for step in STEPS:
        checkpoint["steps"][step["name"]] = {
            "id": step["id"],
            "desc": step["desc"],
            "status": "pending",
            "started_at": None,
            "completed_at": None,
            "error": None,
            "output": None
        }

    _atomic_write(cp_file, checkpoint)
    return checkpoint


def update_checkpoint(source_file: str, step: str, project_dir: str,
                      status: str = "completed", output: str = "",
                      error: str = "") -> dict:
    cp_file = _checkpoint_file(source_file, project_dir)
    if not cp_file.exists():
        raise FileNotFoundError(f"No checkpoint found for {source_file}. Run init first.")

    with open(cp_file, "r", encoding="utf-8") as f:
        checkpoint = json.load(f)

    step_id = STEP_NAMES.get(step) if step in STEP_NAMES else None
    if step_id is None:
        try:
            step_id = int(step)
            step = STEP_MAP.get(step_id, step)
        except ValueError:
            raise ValueError(f"Unknown step: {step}. Valid: {list(STEP_NAMES.keys())}")

    now = datetime.now().isoformat()
    checkpoint["updated_at"] = now
    checkpoint["steps"][step]["status"] = status

    if status == "in_progress":
        checkpoint["steps"][step]["started_at"] = now
        checkpoint["current_step"] = step_id
    elif status == "completed":
        checkpoint["steps"][step]["completed_at"] = now
        checkpoint["steps"][step]["output"] = output
        next_step_id = step_id + 1
        if next_step_id <= len(STEPS):
            checkpoint["current_step"] = next_step_id
        else:
            checkpoint["status"] = "completed"
    elif status == "failed":
        checkpoint["steps"][step]["error"] = error
        checkpoint["errors"].append({
            "step": step,
            "error": error,
            "at": now
        })
        checkpoint["status"] = "failed"
    elif status == "skipped":
        checkpoint["steps"][step]["completed_at"] = now
        checkpoint["steps"][step]["output"] = "SKIPPED"

    _atomic_write(cp_file, checkpoint)
    return checkpoint


def get_status(source_file: str, project_dir: str) -> dict:
    cp_file = _checkpoint_file(source_file, project_dir)
    if not cp_file.exists():
        return {"status": "no_checkpoint", "message": "No checkpoint found. Run init first."}

    with open(cp_file, "r", encoding="utf-8") as f:
        checkpoint = json.load(f)

    completed = sum(1 for s in checkpoint["steps"].values() if s["status"] == "completed")
    total = len(checkpoint["steps"])
    current = checkpoint["current_step"]
    current_name = STEP_MAP.get(current, "unknown")

    return {
        "source_file": checkpoint["source_file"],
        "language": checkpoint["language"],
        "overall_status": checkpoint["status"],
        "progress": f"{completed}/{total}",
        "current_step": f"Step {current}: {current_name}",
        "next_action": _get_next_action(checkpoint),
        "steps": checkpoint["steps"],
        "errors": checkpoint["errors"]
    }


def get_resume_info(source_file: str, project_dir: str) -> dict:
    status = get_status(source_file, project_dir)
    if status.get("status") == "no_checkpoint" or status.get("overall_status") is None:
        return {
            "action": "START_FRESH",
            "message": "No checkpoint found. Start from Step 1.",
            "next_step": 1
        }

    if status.get("overall_status") == "completed":
        return {
            "action": "ALREADY_DONE",
            "message": "All steps completed. No need to resume.",
            "next_step": None
        }

    failed_steps = [
        name for name, info in status["steps"].items()
        if info["status"] == "failed"
    ]

    if failed_steps:
        first_failed = failed_steps[0]
        step_id = STEP_NAMES[first_failed]
        return {
            "action": "RETRY_FAILED",
            "message": f"Step {step_id} ({first_failed}) failed. Retry from there.",
            "next_step": step_id,
            "failed_step": first_failed,
            "error": status["steps"][first_failed].get("error", "Unknown error")
        }

    current = status.get("current_step", 1)
    if isinstance(current, str):
        try:
            current = int(current.split(":")[0].replace("Step ", "").strip())
        except (ValueError, IndexError):
            current = 1

    return {
        "action": "RESUME",
        "message": f"Resume from Step {current}.",
        "next_step": current
    }


def list_checkpoints(project_dir: str) -> list:
    cp_dir = _checkpoint_dir(project_dir)
    if not cp_dir.exists():
        return []

    results = []
    for cp_file in sorted(cp_dir.glob("*.json")):
        try:
            with open(cp_file, "r", encoding="utf-8") as f:
                cp = json.load(f)
            completed = sum(1 for s in cp["steps"].values() if s["status"] == "completed")
            results.append({
                "file": cp["source_file"],
                "language": cp["language"],
                "status": cp["status"],
                "progress": f"{completed}/7",
                "updated_at": cp["updated_at"]
            })
        except (json.JSONDecodeError, KeyError):
            continue

    return results


def clean_checkpoints(project_dir: str, days: int = 7) -> int:
    cp_dir = _checkpoint_dir(project_dir)
    if not cp_dir.exists():
        return 0

    cutoff = datetime.now().timestamp() - (days * 86400)
    removed = 0

    for cp_file in cp_dir.glob("*.json"):
        if cp_file.stat().st_mtime < cutoff:
            cp_file.unlink()
            removed += 1

    return removed


def _get_next_action(checkpoint: dict) -> str:
    if checkpoint["status"] == "completed":
        return "All done! No further action needed."
    if checkpoint["status"] == "failed":
        failed = [n for n, s in checkpoint["steps"].items() if s["status"] == "failed"]
        return f"Fix failure in: {', '.join(failed)}"
    current = checkpoint["current_step"]
    name = STEP_MAP.get(current, "unknown")
    return f"Execute Step {current}: {name}"


def _atomic_write(path: Path, data: dict):
    tmp_path = path.with_suffix(".tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    tmp_path.replace(path)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    cmd = sys.argv[1]

    if cmd == "init":
        if len(sys.argv) < 5:
            print("Usage: checkpoint.py init <source_file> <language> <project_dir>")
            sys.exit(1)
        result = init_checkpoint(sys.argv[2], sys.argv[3], sys.argv[4])
        print(f"✅ Checkpoint initialized for {sys.argv[2]}")
        print(f"   Steps: {len(STEPS)}, Current: Step 1")

    elif cmd == "update":
        if len(sys.argv) < 5:
            print("Usage: checkpoint.py update <source_file> <step> <project_dir> [--status completed|failed|skipped]")
            sys.exit(1)
        status = "completed"
        if "--status" in sys.argv:
            status = sys.argv[sys.argv.index("--status") + 1]
        result = update_checkpoint(sys.argv[2], sys.argv[3], sys.argv[4], status=status)
        step_name = STEP_MAP.get(int(sys.argv[3]) if sys.argv[3].isdigit() else 0, sys.argv[3])
        print(f"✅ Step {sys.argv[3]} ({step_name}): {status}")
        if result["status"] == "completed":
            print(f"🎉 Pipeline completed for {sys.argv[2]}!")
        else:
            print(f"   Next: Step {result['current_step']}")

    elif cmd == "status":
        if len(sys.argv) < 4:
            print("Usage: checkpoint.py status <source_file> <project_dir>")
            sys.exit(1)
        result = get_status(sys.argv[2], sys.argv[3])
        if result.get("status") == "no_checkpoint":
            print("❌ No checkpoint found.")
        else:
            print(f"📊 Status: {result['overall_status']} | Progress: {result['progress']}")
            print(f"   Current: {result['current_step']}")
            print(f"   Next action: {result['next_action']}")
            for name, info in result.get("steps", {}).items():
                icon = {"completed": "✅", "pending": "⬜", "failed": "❌", "skipped": "⏭️", "in_progress": "🔄"}.get(info["status"], "❓")
                print(f"   {icon} Step {info['id']}: {name} — {info['status']}")

    elif cmd == "resume":
        if len(sys.argv) < 4:
            print("Usage: checkpoint.py resume <source_file> <project_dir>")
            sys.exit(1)
        result = get_resume_info(sys.argv[2], sys.argv[3])
        print(f"🔄 Action: {result['action']}")
        print(f"   {result['message']}")
        if result.get("next_step"):
            print(f"   Start from: Step {result['next_step']}")

    elif cmd == "list":
        if len(sys.argv) < 3:
            print("Usage: checkpoint.py list <project_dir>")
            sys.exit(1)
        results = list_checkpoints(sys.argv[2])
        if not results:
            print("No checkpoints found.")
        for r in results:
            print(f"  📄 {r['file']} | {r['language']} | {r['status']} | {r['progress']} | {r['updated_at']}")

    elif cmd == "clean":
        if len(sys.argv) < 3:
            print("Usage: checkpoint.py clean <project_dir> [--days 7]")
            sys.exit(1)
        days = 7
        if "--days" in sys.argv:
            days = int(sys.argv[sys.argv.index("--days") + 1])
        removed = clean_checkpoints(sys.argv[2], days)
        print(f"🗑️ Cleaned {removed} checkpoint(s) older than {days} days")

    else:
        print(f"Unknown command: {cmd}")
        print(__doc__)
        sys.exit(1)
