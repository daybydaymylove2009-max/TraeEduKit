#!/usr/bin/env python3
"""
End-to-End Pipeline Validation Script
> 端到端流水线验证脚本

Validates that the entire AutoTeach pipeline works correctly:
> 验证整个 AutoTeach 流水线是否正常工作：

1. Checkpoint system (init, update, status, resume)
2. Save analysis (atomic writes, rollback)
3. SM-2 spaced repetition
4. DB manager (validate, backup)
5. Skill files (SKILL.md, metadata.json, references)
6. Comment style detection coverage

Usage:
  python validate_pipeline.py [--project-dir <path>] [--fix]
"""

import json
import sys
from datetime import date, timedelta
from pathlib import Path


class PipelineValidator:
    def __init__(self, project_dir: str, fix: bool = False):
        self.project_dir = Path(project_dir)
        self.scripts_dir = self.project_dir / ".trae" / "skills" / "scripts"
        self.skills_dir = self.project_dir / ".trae" / "skills"
        self.edu_db_dir = Path.home() / ".local" / "share" / "trae-education"
        self.fix = fix
        self.results = {"pass": 0, "fail": 0, "warn": 0, "details": []}

    def _record(self, category: str, name: str, status: str, detail: str = ""):
        self.results[status] += 1
        icon = {"pass": "✅", "fail": "❌", "warn": "⚠️"}[status]
        self.results["details"].append({
            "category": category,
            "name": name,
            "status": status,
            "detail": detail
        })
        print(f"  {icon} [{category}] {name}" + (f" — {detail}" if detail else ""))

    def run_all(self):
        print("🔍 AutoTeach Pipeline Validation")
        print("=" * 50)

        self._validate_scripts()
        self._validate_checkpoint()
        self._validate_save_analysis()
        self._validate_sm2()
        self._validate_db_manager()
        self._validate_skill_files()
        self._validate_comment_coverage()
        self._validate_db_integrity()

        print("\n" + "=" * 50)
        total = self.results["pass"] + self.results["fail"] + self.results["warn"]
        print(f"📊 Results: {self.results['pass']}/{total} passed, "
              f"{self.results['fail']} failed, {self.results['warn']} warnings")

        if self.results["fail"] > 0:
            print("\n❌ FAILED checks:")
            for d in self.results["details"]:
                if d["status"] == "fail":
                    print(f"   • [{d['category']}] {d['name']}: {d['detail']}")

        return self.results["fail"] == 0

    def _validate_scripts(self):
        print("\n📦 Script Files")
        scripts = ["checkpoint.py", "save_analysis.py", "spaced_repetition.py",
                    "db_manager.py", "validate_skills.py"]
        for script in scripts:
            path = self.scripts_dir / script
            if path.exists():
                content = path.read_text(encoding="utf-8")
                has_main = 'if __name__ == "__main__"' in content
                has_doc = '"""' in content
                if has_main and has_doc:
                    self._record("script", script, "pass")
                else:
                    missing = []
                    if not has_main:
                        missing.append("__main__ block")
                    if not has_doc:
                        missing.append("docstring")
                    self._record("script", script, "warn", f"Missing: {', '.join(missing)}")
            else:
                self._record("script", script, "fail", "File not found")

    def _validate_checkpoint(self):
        print("\n🔄 Checkpoint System")
        try:
            sys.path.insert(0, str(self.scripts_dir))
            from checkpoint import (
                init_checkpoint, update_checkpoint, get_status,
                get_resume_info, STEPS
            )

            self._record("checkpoint", "import", "pass")

            test_file = "test_validation.rs"
            cp = init_checkpoint(test_file, "rust", str(self.project_dir))
            self._record("checkpoint", "init", "pass" if cp["current_step"] == 1 else "fail",
                         f"current_step={cp['current_step']}")

            cp = update_checkpoint(test_file, "1", str(self.project_dir), status="completed")
            self._record("checkpoint", "update_step1", "pass" if cp["steps"]["read_file"]["status"] == "completed" else "fail")

            status = get_status(test_file, str(self.project_dir))
            self._record("checkpoint", "get_status", "pass" if status["progress"] == "1/7" else "fail",
                         f"progress={status['progress']}")

            resume = get_resume_info(test_file, str(self.project_dir))
            self._record("checkpoint", "resume", "pass" if resume["action"] == "RESUME" else "fail",
                         f"action={resume['action']}")

            cp = update_checkpoint(test_file, "2", str(self.project_dir), status="completed")
            cp = update_checkpoint(test_file, "3", str(self.project_dir), status="completed")
            cp = update_checkpoint(test_file, "4", str(self.project_dir), status="completed")
            cp = update_checkpoint(test_file, "5", str(self.project_dir), status="skipped")
            cp = update_checkpoint(test_file, "6", str(self.project_dir), status="completed")
            cp = update_checkpoint(test_file, "7", str(self.project_dir), status="completed")
            self._record("checkpoint", "full_pipeline",
                         "pass" if cp["status"] == "completed" else "fail",
                         f"status={cp['status']}")

            cp_dir = self.project_dir / ".trae" / "checkpoints"
            cp_file = cp_dir / "test_validation.json"
            if cp_file.exists():
                cp_file.unlink()

        except ImportError as e:
            self._record("checkpoint", "import", "fail", str(e))
        except Exception as e:
            self._record("checkpoint", "runtime", "fail", str(e))

    def _validate_save_analysis(self):
        print("\n💾 Save Analysis (Transaction Safety)")
        try:
            sys.path.insert(0, str(self.scripts_dir))
            from save_analysis import _atomic_write_json, _atomic_write_text, _safe_next_review_date

            test_dir = self.edu_db_dir / "docs"
            test_dir.mkdir(parents=True, exist_ok=True)

            test_json = test_dir / "_validation_test.json"
            _atomic_write_json(test_json, {"test": True, "value": 42})
            with open(test_json, "r", encoding="utf-8") as f:
                data = json.load(f)
            self._record("save", "atomic_write_json",
                         "pass" if data["test"] is True and data["value"] == 42 else "fail")

            test_text = test_dir / "_validation_test.md"
            _atomic_write_text(test_text, "# Test Content\nHello!")
            content = test_text.read_text(encoding="utf-8")
            self._record("save", "atomic_write_text",
                         "pass" if content == "# Test Content\nHello!" else "fail")

            next_review = _safe_next_review_date()
            expected = (date.today() + timedelta(days=1)).isoformat()
            self._record("save", "safe_next_review_date",
                         "pass" if next_review == expected else "fail",
                         f"got={next_review} expected={expected}")

            for f in [test_json, test_text]:
                if f.exists():
                    f.unlink()
            for suffix in [".bak", ".tmp"]:
                for f in test_dir.glob(f"*{suffix}"):
                    f.unlink()

        except ImportError as e:
            self._record("save", "import", "fail", str(e))
        except Exception as e:
            self._record("save", "runtime", "fail", str(e))

    def _validate_sm2(self):
        print("\n🧠 SM-2 Spaced Repetition")
        try:
            sys.path.insert(0, str(self.scripts_dir))
            from spaced_repetition import calculate_sm2

            r1 = calculate_sm2(5, 2.5, 0, 0)
            self._record("sm2", "quality5_rep0",
                         "pass" if r1["interval"] == 1 and r1["repetition"] == 1 else "fail",
                         f"interval={r1['interval']} rep={r1['repetition']}")

            r2 = calculate_sm2(5, 2.5, 1, 1)
            self._record("sm2", "quality5_rep1",
                         "pass" if r2["interval"] == 6 and r2["repetition"] == 2 else "fail",
                         f"interval={r2['interval']} rep={r2['repetition']}")

            r3 = calculate_sm2(5, 2.6, 2, 6)
            self._record("sm2", "quality5_rep2",
                         "pass" if r3["interval"] == 16 and r3["repetition"] == 3 else "fail",
                         f"interval={r3['interval']} rep={r3['repetition']} (EF=2.6, 6*2.6=15.6→16)")

            r4 = calculate_sm2(1, 2.5, 2, 6)
            self._record("sm2", "quality1_reset",
                         "pass" if r4["interval"] == 1 and r4["repetition"] == 0 else "fail",
                         f"interval={r4['interval']} rep={r4['repetition']}")

            r5 = calculate_sm2(3, 2.5, 0, 0)
            self._record("sm2", "quality3_rep0",
                         "pass" if r5["interval"] == 1 and r5["repetition"] == 1 else "fail",
                         f"interval={r5['interval']} rep={r5['repetition']}")

            try:
                calculate_sm2(6, 2.5, 0, 0)
                self._record("sm2", "invalid_quality_rejected", "fail", "Should raise ValueError")
            except ValueError:
                self._record("sm2", "invalid_quality_rejected", "pass")

        except ImportError as e:
            self._record("sm2", "import", "fail", str(e))
        except Exception as e:
            self._record("sm2", "runtime", "fail", str(e))

    def _validate_db_manager(self):
        print("\n🗄️ DB Manager")
        try:
            sys.path.insert(0, str(self.scripts_dir))
            from db_manager import validate_db

            issues = validate_db()
            errors = [i for i in issues if i[0] == "ERROR"]
            warns = [i for i in issues if i[0] == "WARN"]

            if errors:
                self._record("db", "validate", "fail",
                             f"{len(errors)} errors: {'; '.join(e[1] for e in errors[:3])}")
            elif warns:
                self._record("db", "validate", "warn",
                             f"{len(warns)} warnings: {'; '.join(w[1] for w in warns[:3])}")
            else:
                self._record("db", "validate", "pass")

        except ImportError as e:
            self._record("db", "import", "fail", str(e))
        except Exception as e:
            self._record("db", "runtime", "fail", str(e))

    def _validate_skill_files(self):
        print("\n📋 Skill Files")
        expected_skills = [
            "01_Core_UniversalTeacher",
            "02_Learn_AutoTeach",
            "02_Learn_TeachMe",
            "03_Practice_Challenge",
            "03_Practice_Flashcards",
            "03_Practice_QuizMe",
            "04_Visual_Ascii",
            "04_Visual_Demo",
            "04_Visual_Roadmap",
            "05_Track_Progress",
            "05_Track_SaveProgress",
            "05_Track_Summary",
            "06_Meta_InitEdu",
        ]

        for skill_name in expected_skills:
            skill_dir = self.skills_dir / skill_name
            skill_md = skill_dir / "SKILL.md"
            meta_json = skill_dir / "metadata.json"

            if not skill_dir.exists():
                self._record("skill", skill_name, "fail", "Directory not found")
                continue

            if not skill_md.exists():
                self._record("skill", skill_name, "fail", "SKILL.md not found")
                continue

            content = skill_md.read_text(encoding="utf-8")
            has_frontmatter = content.strip().startswith("---")
            has_name = "name:" in content[:200]

            if has_frontmatter and has_name:
                self._record("skill", skill_name, "pass")
            else:
                missing = []
                if not has_frontmatter:
                    missing.append("frontmatter")
                if not has_name:
                    missing.append("name field")
                self._record("skill", skill_name, "warn", f"Missing: {', '.join(missing)}")

            if meta_json.exists():
                try:
                    with open(meta_json, "r", encoding="utf-8") as f:
                        meta = json.load(f)
                    if "name" in meta and "version" in meta:
                        self._record("skill", f"{skill_name}/metadata", "pass")
                    else:
                        self._record("skill", f"{skill_name}/metadata", "warn", "Missing name or version")
                except json.JSONDecodeError:
                    self._record("skill", f"{skill_name}/metadata", "fail", "Invalid JSON")

        auto_teach = self.skills_dir / "02_Learn_AutoTeach" / "SKILL.md"
        if auto_teach.exists():
            content = auto_teach.read_text(encoding="utf-8")
            has_checkpoint = "checkpoint" in content.lower()
            has_verify = "Verify Step" in content
            has_3layer = "3-Layer" in content or "3 层" in content

            self._record("skill", "AutoTeach:checkpoint", "pass" if has_checkpoint else "fail",
                         "Checkpoint system referenced" if has_checkpoint else "No checkpoint reference")
            self._record("skill", "AutoTeach:verify", "pass" if has_verify else "fail",
                         "Step verification present" if has_verify else "No step verification")
            self._record("skill", "AutoTeach:3layer_comments", "pass" if has_3layer else "warn",
                         "3-layer comment detection" if has_3layer else "No 3-layer detection")

    def _validate_comment_coverage(self):
        print("\n💬 Comment Style Coverage")
        try:
            ls_path = self.skills_dir / "02_Learn_AutoTeach" / "references" / "language-strategies.md"
            if not ls_path.exists():
                self._record("comments", "language-strategies.md", "fail", "File not found")
                return

            content = ls_path.read_text(encoding="utf-8")

            required_languages = ["Rust", "Python", "JavaScript", "C++", "Java", "Go",
                                  "Ruby", "Lua", "Haskell", "MATLAB", "Erlang", "Fortran",
                                  "Elixir", "SQL", "HTML"]

            for lang in required_languages:
                if lang in content:
                    self._record("comments", f"{lang} strategy", "pass")
                else:
                    self._record("comments", f"{lang} strategy", "warn", "Not found in language-strategies.md")

            has_shebang = "shebang" in content.lower() or "#!" in content
            self._record("comments", "shebang detection", "pass" if has_shebang else "warn",
                         "Shebang detection present" if has_shebang else "No shebang detection")

            has_disambiguation = "disambiguat" in content.lower() or "消歧" in content
            self._record("comments", "disambiguation", "pass" if has_disambiguation else "warn",
                         "Disambiguation logic present" if has_disambiguation else "No disambiguation")

        except Exception as e:
            self._record("comments", "runtime", "fail", str(e))

    def _validate_db_integrity(self):
        print("\n🗄️ DB File Integrity")
        required_files = {
            "student.json": ["name", "level"],
            "dashboard.json": ["last_session", "stats", "topics"],
        }

        for filename, required_fields in required_files.items():
            filepath = self.edu_db_dir / filename
            if not filepath.exists():
                self._record("db_integrity", filename, "warn", "File not found")
                continue

            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    data = json.load(f)

                missing = [f for f in required_fields if f not in data]
                if missing:
                    self._record("db_integrity", filename, "warn",
                                 f"Missing fields: {', '.join(missing)}")
                else:
                    self._record("db_integrity", filename, "pass")
            except json.JSONDecodeError:
                self._record("db_integrity", filename, "fail", "Invalid JSON")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Validate AutoTeach pipeline end-to-end")
    parser.add_argument("--project-dir", default=".", help="Project root directory")
    parser.add_argument("--fix", action="store_true", help="Attempt to fix issues")
    args = parser.parse_args()

    project_dir = str(Path(args.project_dir).resolve())
    validator = PipelineValidator(project_dir, fix=args.fix)
    success = validator.run_all()
    sys.exit(0 if success else 1)
