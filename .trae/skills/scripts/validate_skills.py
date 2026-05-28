#!/usr/bin/env python3
"""
EduSkill 质量检查脚本
> EduSkill Quality Validation Script
自动验证 Skill 目录结构、SKILL.md 格式、metadata.json 和依赖关系
"""

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional


@dataclass
class ValidationResult:
    skill_name: str
    skill_path: Path
    errors: list = field(default_factory=list)
    warnings: list = field(default_factory=list)

    @property
    def is_valid(self):
        return len(self.errors) == 0


class EduSkillValidator:
    VALID_NAME_PATTERN = re.compile(r'^\d{2}_[A-Za-z]+_[A-Za-z]+$')
    FRONTMATTER_PATTERN = re.compile(r'^---\s*\n(.*?)\n---\s*\n', re.DOTALL)
    VALID_CATEGORIES = ['meta', 'core', 'learning', 'practice', 'visualization', 'tracking', 'planning']

    def __init__(self, skills_dir: Path):
        self.skills_dir = skills_dir

    IGNORED_DIRS = {"scripts", "assets", "references", "__pycache__", ".git"}

    def validate_all(self):
        results = []
        for skill_dir in sorted(self.skills_dir.iterdir()):
            if skill_dir.is_dir() and not skill_dir.name.startswith('.'):
                if skill_dir.name in self.IGNORED_DIRS:
                    continue
                if not (skill_dir / "SKILL.md").exists():
                    continue
                result = self.validate_skill(skill_dir)
                results.append(result)
        return results

    def validate_skill(self, skill_dir):
        result = ValidationResult(
            skill_name=skill_dir.name,
            skill_path=skill_dir
        )
        self._check_directory_naming(skill_dir, result)
        self._check_skill_md(skill_dir, result)
        self._check_metadata_json(skill_dir, result)
        self._check_directory_structure(skill_dir, result)
        return result

    def _check_directory_naming(self, skill_dir, result):
        name = skill_dir.name
        if not self.VALID_NAME_PATTERN.match(name):
            result.warnings.append(
                f"目录命名不符合编号规范: {name} (期望格式: XX_Category_Name)"
            )
        parts = name.split('_')
        if len(parts) >= 1:
            try:
                num = int(parts[0])
                if num not in [0, 1, 2, 3, 4, 5, 6, 99]:
                    result.warnings.append(
                        f"层级编号 {num} 不在标准范围内 (0-6, 99)"
                    )
            except ValueError:
                result.errors.append(f"目录编号不是有效数字: {parts[0]}")

    def _check_skill_md(self, skill_dir, result):
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            result.errors.append("缺少 SKILL.md 文件")
            return
        content = skill_md.read_text(encoding="utf-8")
        frontmatter_match = self.FRONTMATTER_PATTERN.match(content)
        if not frontmatter_match:
            result.errors.append("SKILL.md 缺少 YAML frontmatter")
            return
        frontmatter = frontmatter_match.group(1)
        if "name:" not in frontmatter:
            result.errors.append("SKILL.md frontmatter 缺少 'name' 字段")
        if "description:" not in frontmatter:
            result.errors.append("SKILL.md frontmatter 缺少 'description' 字段")
        else:
            desc_match = re.search(r'description:\s*(.+?)(?:\n|$)', frontmatter)
            if desc_match:
                desc = desc_match.group(1).strip()
                if len(desc) < 20:
                    result.warnings.append(
                        f"description 过短 ({len(desc)} 字符)，建议至少 20 字符"
                    )
        if "dependencies:" not in frontmatter:
            result.warnings.append("SKILL.md frontmatter 缺少 'dependencies' 字段 (建议添加)")

    def _check_metadata_json(self, skill_dir, result):
        metadata = skill_dir / "metadata.json"
        if not metadata.exists():
            result.warnings.append("缺少 metadata.json 文件 (建议添加)")
            return
        try:
            data = json.loads(metadata.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            result.errors.append(f"metadata.json JSON 解析错误: {e}")
            return
        required_fields = ["name", "version", "description", "category"]
        for f in required_fields:
            if f not in data:
                result.errors.append(f"metadata.json 缺少必需字段: '{f}'")
        if "category" in data and data["category"] not in self.VALID_CATEGORIES:
            result.warnings.append(
                f"metadata.json category '{data['category']}' 不在标准分类中: {self.VALID_CATEGORIES}"
            )
        if "dependencies" in data:
            for dep in data["dependencies"]:
                dep_dir = self.skills_dir / dep
                if not dep_dir.exists():
                    result.errors.append(f"metadata.json 依赖的 Skill 不存在: {dep}")

    PROMPT_ONLY_SKILLS = {
        "02_Learn_AskTeacher",
        "03_Practice_Flashcards",
        "04_Visual_Ascii",
        "04_Visual_Compare",
        "04_Visual_Roadmap",
        "05_Track_Progress",
        "05_Track_SaveProgress",
        "05_Track_Summary",
        "06_Meta_InitEdu",
        "06_Meta_Motivate",
        "06_Meta_ResetEdu",
    }

    def _check_directory_structure(self, skill_dir, result):
        if skill_dir.name in self.PROMPT_ONLY_SKILLS:
            return
        expected_dirs = ["references", "scripts", "assets"]
        has_resource_dir = any(
            (skill_dir / d).exists() for d in expected_dirs
        )
        has_root_resource = any(
            f.suffix in ('.html', '.py', '.js', '.mjs', '.sh', '.csv', '.json')
            for f in skill_dir.iterdir()
            if f.is_file() and f.name not in ('SKILL.md', 'metadata.json', 'AGENTS.md')
        )
        if not has_resource_dir and not has_root_resource:
            result.warnings.append(
                "缺少资源目录 (references/scripts/assets)，建议添加"
            )


def check_circular_deps(skills_dir):
    deps_map = {}
    for skill_dir in sorted(skills_dir.iterdir()):
        if skill_dir.is_dir() and not skill_dir.name.startswith('.'):
            metadata = skill_dir / "metadata.json"
            if metadata.exists():
                try:
                    data = json.loads(metadata.read_text(encoding="utf-8"))
                    deps_map[skill_dir.name] = data.get("dependencies", [])
                except json.JSONDecodeError:
                    pass
    cycles = []
    visited = set()
    path = set()

    def dfs(node, current_path):
        if node in path:
            cycle_start = current_path.index(node)
            cycles.append(current_path[cycle_start:] + [node])
            return
        if node in visited:
            return
        visited.add(node)
        path.add(node)
        current_path.append(node)
        for dep in deps_map.get(node, []):
            if dep in deps_map:
                dfs(dep, current_path[:])
        path.discard(node)

    for node in deps_map:
        dfs(node, [])

    return cycles


def print_results(results, verbose=False):
    total = len(results)
    valid = sum(1 for r in results if r.is_valid)
    total_errors = sum(len(r.errors) for r in results)
    total_warnings = sum(len(r.warnings) for r in results)

    print("\n" + "=" * 60)
    print("📊 EduSkill 质量检查报告 / Quality Report")
    print("=" * 60)
    print(f"总计 / Total: {total} 个 Skill")
    print(f"✅ 通过 / Passed: {valid} 个")
    print(f"❌ 失败 / Failed: {total - valid} 个")
    print(f"🔴 错误 / Errors: {total_errors} 个")
    print(f"🟡 警告 / Warnings: {total_warnings} 个")
    print("=" * 60)

    for result in results:
        if result.errors or result.warnings or verbose:
            print(f"\n📁 {result.skill_name}")
            for error in result.errors:
                print(f"   🔴 {error}")
            for warning in result.warnings:
                print(f"   🟡 {warning}")

    print("\n" + "=" * 60)
    return 0 if total_errors == 0 else 1


def main():
    parser = argparse.ArgumentParser(description="EduSkill 质量检查脚本")
    parser.add_argument(
        "--skills-dir",
        type=Path,
        default=Path(__file__).parent.parent,
        help="Skills 目录路径"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="显示详细信息"
    )
    parser.add_argument(
        "--check-cycles",
        action="store_true",
        help="检查循环依赖"
    )

    args = parser.parse_args()

    if not args.skills_dir.exists():
        print(f"❌ Skills 目录不存在: {args.skills_dir}")
        return 1

    validator = EduSkillValidator(args.skills_dir)
    results = validator.validate_all()
    exit_code = print_results(results, args.verbose)

    if args.check_cycles:
        cycles = check_circular_deps(args.skills_dir)
        if cycles:
            print("\n🔴 检测到循环依赖 / Circular dependencies detected:")
            for cycle in cycles:
                print(f"   {' → '.join(cycle)}")
            exit_code = 1
        else:
            print("\n✅ 无循环依赖 / No circular dependencies")

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
