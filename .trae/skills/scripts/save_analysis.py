#!/usr/bin/env python3
"""
Save Analysis Results to Education DB (Transaction-Safe)
> 保存分析结果到教育数据库（事务安全）

Features:
- Atomic writes (write to .tmp then rename) — no partial files
- Transaction rollback on failure — restores original files
- Backup before overwrite — .bak copies kept
- Verification after write — reads back to confirm

> 特性：
> - 原子写入（先写 .tmp 再重命名）——不会产生半截文件
> - 失败时事务回滚——恢复原始文件
> - 覆盖前备份——保留 .bak 副本
> - 写入后验证——读回来确认
"""

import argparse
import json
import shutil
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import Optional


EDU_DB_DIR = Path.home() / ".local" / "share" / "trae-education"


def _atomic_write_json(path: Path, data: dict, backup: bool = True):
    if backup and path.exists():
        bak_path = path.with_suffix(path.suffix + ".bak")
        shutil.copy2(path, bak_path)
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    with open(tmp_path, "r", encoding="utf-8") as f:
        json.load(f)
    tmp_path.replace(path)


def _atomic_write_text(path: Path, content: str, backup: bool = True):
    if backup and path.exists():
        bak_path = Path(str(path) + ".bak")
        shutil.copy2(path, bak_path)
    tmp_path = Path(str(path) + ".tmp")
    tmp_path.write_text(content, encoding="utf-8")
    if tmp_path.read_text(encoding="utf-8") != content:
        tmp_path.unlink()
        raise IOError(f"Write verification failed for {path}")
    tmp_path.replace(path)


def _safe_next_review_date() -> str:
    return (date.today() + timedelta(days=1)).isoformat()


def save_analysis(
    filename: str,
    slug: str,
    language: str,
    concepts: list,
    difficulty: str = "beginner",
    source_file: str = "",
    analysis_content: str = "",
    annotations_added: bool = True,
    project_dir: str = "",
):
    today = date.today().isoformat()
    saved_files = []
    rollback_needed = True

    try:
        # 1. Save analysis document
        docs_dir = EDU_DB_DIR / "docs"
        docs_dir.mkdir(parents=True, exist_ok=True)
        doc_path = docs_dir / f"{slug}-analysis.md"
        content = analysis_content if analysis_content else f"# {filename} Analysis\n\nAnalyzed on {today}.\n"
        _atomic_write_text(doc_path, content)
        saved_files.append(("doc", doc_path))

        if project_dir:
            local_docs = Path(project_dir) / "docs"
            local_docs.mkdir(parents=True, exist_ok=True)
            local_path = local_docs / f"{slug}-analysis.md"
            _atomic_write_text(local_path, content, backup=False)
            saved_files.append(("local_doc", local_path))

        # 2. Create/update topic file with SM-2
        topics_dir = EDU_DB_DIR / "topics"
        topics_dir.mkdir(parents=True, exist_ok=True)
        topic_path = topics_dir / f"{slug}.json"

        if topic_path.exists():
            with open(topic_path, "r", encoding="utf-8") as f:
                topic = json.load(f)
            topic["last_reviewed"] = today
            topic["concepts"] = concepts
        else:
            topic = {
                "name": f"{filename} Analysis",
                "slug": slug,
                "status": "learned",
                "depth": "surface",
                "first_seen": today,
                "last_reviewed": today,
                "next_review": _safe_next_review_date(),
                "sm2": {"easiness_factor": 2.5, "repetition": 0, "interval": 1},
                "source_file": source_file,
                "concepts": concepts,
                "quiz_scores": [],
                "misconceptions": [],
                "prerequisites": [],
                "related_topics": [],
                "notes": ""
            }

        _atomic_write_json(topic_path, topic)
        saved_files.append(("topic", topic_path))

        # 3. Update dashboard
        dashboard_path = EDU_DB_DIR / "dashboard.json"
        if dashboard_path.exists():
            with open(dashboard_path, "r", encoding="utf-8") as f:
                dashboard = json.load(f)
        else:
            dashboard = {
                "last_session": today,
                "current_topic": "",
                "total_quizzes": 0,
                "average_score": 0,
                "stats": {"weak": 0, "learned": 0, "solid": 0},
                "topics": {}
            }

        dashboard["last_session"] = today
        dashboard["current_topic"] = slug
        dashboard["topics"][slug] = {
            "status": topic["status"],
            "depth": topic.get("depth", "surface"),
            "last_reviewed": today,
            "next_review": topic.get("next_review", today),
            "sm2": topic.get("sm2", {"easiness_factor": 2.5, "repetition": 0, "interval": 1}),
            "quiz_scores": topic.get("quiz_scores", []),
            "misconceptions": topic.get("misconceptions", [])
        }

        weak = learned = solid = 0
        for t in dashboard["topics"].values():
            status = t.get("status", "learned")
            if status == "weak":
                weak += 1
            elif status == "solid":
                solid += 1
            else:
                learned += 1
        dashboard["stats"] = {"weak": weak, "learned": learned, "solid": solid}

        _atomic_write_json(dashboard_path, dashboard)
        saved_files.append(("dashboard", dashboard_path))

        # 4. Append to session log
        sessions_dir = EDU_DB_DIR / "sessions"
        sessions_dir.mkdir(parents=True, exist_ok=True)
        session_path = sessions_dir / f"{today}.jsonl"
        entry = {
            "time": today,
            "event": "auto-teach",
            "file": filename,
            "language": language,
            "concepts_found": concepts,
            "annotations_added": annotations_added
        }
        with open(session_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        saved_files.append(("session", session_path))

        # 5. Update project-local knowledge_gaps.md
        kg_path = None
        if project_dir:
            memory_dir = Path(project_dir) / "memory"
            memory_dir.mkdir(parents=True, exist_ok=True)
            kg_path = memory_dir / "knowledge_gaps.md"
            if kg_path.exists():
                kg_content = kg_path.read_text(encoding="utf-8")
            else:
                kg_content = "# Knowledge Gaps\n\n## Learned\n\n## Weak\n\n## To Review\n"
            if slug not in kg_content:
                learned_section = kg_content.find("## Learned")
                if learned_section != -1:
                    insert_pos = kg_content.find("\n", learned_section) + 1
                    kg_content = kg_content[:insert_pos] + f"- {slug}: {', '.join(concepts)}\n" + kg_content[insert_pos:]
                    _atomic_write_text(kg_path, kg_content, backup=False)
                    saved_files.append(("knowledge_gaps", kg_path))

        rollback_needed = False

        print(f"✅ Analysis saved successfully! ({len(saved_files)} files)")
        for label, path in saved_files:
            print(f"   📄 {label}: {path}")

        return True

    except Exception as e:
        if rollback_needed:
            print(f"❌ Save FAILED: {e}")
            print(f"   Attempting rollback...")
            _rollback(saved_files)
        raise


def _rollback(saved_files: list):
    for label, path in saved_files:
        bak_path = Path(str(path) + ".bak") if path.suffix != ".json" else path.with_suffix(path.suffix + ".bak")
        if bak_path.exists():
            try:
                shutil.copy2(bak_path, path)
                print(f"   ↩️ Restored: {path}")
            except Exception as restore_err:
                print(f"   ⚠️ Could not restore {path}: {restore_err}")
        else:
            try:
                if path.exists():
                    path.unlink()
                    print(f"   🗑️ Removed (no backup): {path}")
            except Exception as rm_err:
                print(f"   ⚠️ Could not remove {path}: {rm_err}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Save analysis results to education DB (transaction-safe)")
    parser.add_argument("--filename", required=True, help="Name of the analyzed file")
    parser.add_argument("--slug", required=True, help="URL-safe slug for the topic")
    parser.add_argument("--language", required=True, help="Programming language")
    parser.add_argument("--concepts", required=True, help="Comma-separated list of concepts")
    parser.add_argument("--difficulty", default="beginner", help="Difficulty level")
    parser.add_argument("--source-file", default="", help="Full path to source file")
    parser.add_argument("--analysis-file", default="", help="Path to analysis markdown file (will be copied)")
    parser.add_argument("--project-dir", default="", help="Project root directory for local copies")
    parser.add_argument("--no-annotations", action="store_true", help="Annotations were NOT added to source")

    args = parser.parse_args()

    concepts = [c.strip() for c in args.concepts.split(",")]

    analysis_content = ""
    if args.analysis_file:
        try:
            analysis_content = Path(args.analysis_file).read_text(encoding="utf-8")
        except FileNotFoundError:
            pass

    try:
        save_analysis(
            filename=args.filename,
            slug=args.slug,
            language=args.language,
            concepts=concepts,
            difficulty=args.difficulty,
            source_file=args.source_file,
            analysis_content=analysis_content,
            annotations_added=not args.no_annotations,
            project_dir=args.project_dir,
        )
    except Exception as e:
        print(f"\n💥 Fatal error: {e}")
        sys.exit(1)
