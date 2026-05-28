#!/usr/bin/env python3
"""
Education DB Manager — Backup, Restore, Validate, Export
> 教育数据库管理器 — 备份、恢复、校验、导出
"""

import argparse
import json
import shutil
from datetime import date
from pathlib import Path
from typing import Optional


EDU_DB_DIR = Path.home() / ".local" / "share" / "trae-education"
REQUIRED_SUBDIRS = ["docs", "topics", "quizzes", "sessions"]
REQUIRED_FILES = {
    "student.json": {
        "name": str, "age": str, "level": str,
        "known_subjects": list, "learning_style": list,
        "goals": list, "interests": list
    },
    "dashboard.json": {
        "last_session": str, "current_topic": str,
        "total_quizzes": int, "average_score": (int, float),
        "stats": dict, "topics": dict
    }
}


def validate_db(db_dir: Path = None) -> list:
    """
    Validate education DB structure and data integrity
    > 校验教育数据库结构和数据完整性
    """
    if db_dir is None:
        db_dir = EDU_DB_DIR

    issues = []

    if not db_dir.exists():
        issues.append(("ERROR", f"DB directory does not exist: {db_dir}"))
        return issues

    for subdir in REQUIRED_SUBDIRS:
        if not (db_dir / subdir).exists():
            issues.append(("WARN", f"Missing subdirectory: {subdir}"))

    for filename, schema in REQUIRED_FILES.items():
        filepath = db_dir / filename
        if not filepath.exists():
            issues.append(("ERROR", f"Missing required file: {filename}"))
            continue

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except json.JSONDecodeError as e:
            issues.append(("ERROR", f"Invalid JSON in {filename}: {e}"))
            continue

        for field, expected_type in schema.items():
            if field not in data:
                issues.append(("WARN", f"{filename} missing field: {field}"))
            elif not isinstance(data[field], expected_type):
                issues.append(("WARN", f"{filename} field '{field}' has wrong type: expected {expected_type}, got {type(data[field])}"))

    for topic_file in (db_dir / "topics").glob("*.json"):
        try:
            with open(topic_file, 'r', encoding='utf-8') as f:
                topic = json.load(f)
            if "name" not in topic:
                issues.append(("WARN", f"Topic {topic_file.name} missing 'name'"))
            if "status" not in topic:
                issues.append(("WARN", f"Topic {topic_file.name} missing 'status'"))
        except json.JSONDecodeError:
            issues.append(("ERROR", f"Invalid JSON in topic: {topic_file.name}"))

    return issues


def backup_db(db_dir: Path = None, backup_dir: Path = None) -> Path:
    """
    Create a timestamped backup of the education DB
    > 创建带时间戳的教育数据库备份
    """
    if db_dir is None:
        db_dir = EDU_DB_DIR
    if backup_dir is None:
        backup_dir = db_dir / "backups"

    backup_dir.mkdir(parents=True, exist_ok=True)
    timestamp = date.today().isoformat()
    backup_path = backup_dir / f"edu-backup-{timestamp}"

    if backup_path.exists():
        shutil.rmtree(backup_path)

    shutil.copytree(db_dir, backup_path, ignore=shutil.ignore_patterns("backups"))
    print(f"✅ Backup created: {backup_path}")
    return backup_path


def restore_db(backup_path: Path, db_dir: Path = None) -> None:
    """
    Restore education DB from a backup
    > 从备份恢复教育数据库
    """
    if db_dir is None:
        db_dir = EDU_DB_DIR

    if not backup_path.exists():
        raise FileNotFoundError(f"Backup not found: {backup_path}")

    if db_dir.exists():
        shutil.rmtree(db_dir)

    shutil.copytree(backup_path, db_dir, ignore=shutil.ignore_patterns("backups"))
    print(f"✅ Restored from: {backup_path}")


def export_csv(db_dir: Path = None, output_dir: Path = None) -> list:
    """
    Export education data to CSV files
    > 导出教育数据为 CSV 文件
    """
    if db_dir is None:
        db_dir = EDU_DB_DIR
    if output_dir is None:
        output_dir = db_dir / "exports"

    output_dir.mkdir(parents=True, exist_ok=True)
    exported = []

    # Export topics
    topics_dir = db_dir / "topics"
    if topics_dir.exists():
        csv_path = output_dir / "topics.csv"
        with open(csv_path, 'w', encoding='utf-8') as f:
            f.write("name,slug,status,depth,last_reviewed,next_review,easiness_factor,repetition,interval\n")
            for topic_file in topics_dir.glob("*.json"):
                try:
                    with open(topic_file, 'r', encoding='utf-8') as tf:
                        topic = json.load(tf)
                    sm2 = topic.get("sm2", {})
                    f.write(f'"{topic.get("name","")}",{topic.get("slug","")},{topic.get("status","")},'
                            f'{topic.get("depth","")},{topic.get("last_reviewed","")},{topic.get("next_review","")},'
                            f'{sm2.get("easiness_factor",2.5)},{sm2.get("repetition",0)},{sm2.get("interval",0)}\n')
                except (json.JSONDecodeError, KeyError):
                    continue
        exported.append(csv_path)

    # Export dashboard
    dashboard_file = db_dir / "dashboard.json"
    if dashboard_file.exists():
        csv_path = output_dir / "dashboard.csv"
        with open(dashboard_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        with open(csv_path, 'w', encoding='utf-8') as f:
            f.write("key,value\n")
            f.write(f'last_session,{data.get("last_session","")}\n')
            f.write(f'current_topic,{data.get("current_topic","")}\n')
            f.write(f'total_quizzes,{data.get("total_quizzes",0)}\n')
            f.write(f'average_score,{data.get("average_score",0)}\n')
            for k, v in data.get("stats", {}).items():
                f.write(f'stats_{k},{v}\n')
        exported.append(csv_path)

    # Export student profile
    student_file = db_dir / "student.json"
    if student_file.exists():
        csv_path = output_dir / "student.csv"
        with open(student_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        with open(csv_path, 'w', encoding='utf-8') as f:
            f.write("key,value\n")
            for k, v in data.items():
                if isinstance(v, list):
                    f.write(f'{k},"{";".join(str(i) for i in v)}"\n')
                elif isinstance(v, dict):
                    f.write(f'{k},"{json.dumps(v, ensure_ascii=False)}"\n')
                else:
                    f.write(f'{k},{v}\n')
        exported.append(csv_path)

    for p in exported:
        print(f"📄 Exported: {p}")
    return exported


def init_db(db_dir: Path = None) -> None:
    """
    Initialize education DB with default files
    > 用默认文件初始化教育数据库
    """
    if db_dir is None:
        db_dir = EDU_DB_DIR

    for subdir in REQUIRED_SUBDIRS:
        (db_dir / subdir).mkdir(parents=True, exist_ok=True)

    student_file = db_dir / "student.json"
    if not student_file.exists():
        default_student = {
            "name": "Learner", "age": "adult", "level": "beginner",
            "known_subjects": [], "learning_style": ["examples_first", "analogies"],
            "frustrations": [], "goals": [{"goal": "Learn", "deadline": None}],
            "interests": [], "teacher_persona": "friendly older friend"
        }
        with open(student_file, 'w', encoding='utf-8') as f:
            json.dump(default_student, f, indent=2, ensure_ascii=False)
        print(f"✅ Created: {student_file}")

    dashboard_file = db_dir / "dashboard.json"
    if not dashboard_file.exists():
        default_dashboard = {
            "last_session": date.today().isoformat(), "current_topic": "",
            "total_quizzes": 0, "average_score": 0,
            "stats": {"weak": 0, "learned": 0, "solid": 0}, "topics": {}
        }
        with open(dashboard_file, 'w', encoding='utf-8') as f:
            json.dump(default_dashboard, f, indent=2, ensure_ascii=False)
        print(f"✅ Created: {dashboard_file}")

    print(f"✅ DB initialized at: {db_dir}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Education DB Manager")
    parser.add_argument("command", choices=["validate", "backup", "restore", "export", "init"])
    parser.add_argument("--db-dir", type=Path, default=None)
    parser.add_argument("--backup-path", type=Path, default=None)

    args = parser.parse_args()
    db_dir = args.db_dir or EDU_DB_DIR

    if args.command == "validate":
        issues = validate_db(db_dir)
        if not issues:
            print("✅ DB is valid — no issues found")
        else:
            for level, msg in issues:
                icon = "🔴" if level == "ERROR" else "🟡"
                print(f"{icon} [{level}] {msg}")

    elif args.command == "backup":
        backup_db(db_dir, args.backup_path)

    elif args.command == "restore":
        if not args.backup_path:
            print("❌ --backup-path is required for restore")
        else:
            restore_db(args.backup_path, db_dir)

    elif args.command == "export":
        export_csv(db_dir)

    elif args.command == "init":
        init_db(db_dir)
