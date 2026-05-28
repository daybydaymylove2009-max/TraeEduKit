#!/usr/bin/env python3
"""
SM-2 Spaced Repetition Algorithm
> SM-2 间隔重复算法

Implements the SuperMemo SM-2 algorithm for optimal review scheduling.
Based on: https://super-memory.com/english/ol/sm2.htm

> 实现SuperMemo SM-2算法用于最优复习调度。
> 基于：https://super-memory.com/english/ol/sm2.htm
"""

import json
from datetime import date, timedelta
from pathlib import Path
from typing import Optional


def calculate_sm2(quality: int, easiness_factor: float = 2.5,
                  repetition: int = 0, interval: int = 0):
    """
    SM-2 Algorithm Core
    > SM-2 算法核心

    Args:
        quality: Response quality (0-5)
            5 - Perfect response (完美回答)
            4 - Correct after hesitation (犹豫后正确)
            3 - Correct with difficulty (困难但正确)
            2 - Incorrect, but remembered upon seeing answer (错误，看到答案后想起)
            1 - Incorrect, answer seemed easy to recall (错误，答案看起来很容易)
            0 - Complete blackout (完全忘记)
        easiness_factor: Current EF (default 2.5, min 1.3)
        repetition: Current repetition count
        interval: Current interval in days

    Returns:
        dict with: easiness_factor, repetition, interval, next_review
    """
    if quality < 0 or quality > 5:
        raise ValueError(f"Quality must be 0-5, got {quality}")

    # Calculate new easiness factor
    new_ef = easiness_factor + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02))
    if new_ef < 1.3:
        new_ef = 1.3

    # Calculate new repetition and interval
    if quality >= 3:
        if repetition == 0:
            new_interval = 1
            new_repetition = 1
        elif repetition == 1:
            new_interval = 6
            new_repetition = 2
        else:
            new_interval = round(interval * new_ef)
            new_repetition = repetition + 1
    else:
        new_repetition = 0
        new_interval = 1

    next_review = date.today() + timedelta(days=new_interval)

    return {
        "easiness_factor": round(new_ef, 2),
        "repetition": new_repetition,
        "interval": new_interval,
        "next_review": next_review.isoformat(),
        "quality": quality
    }


def update_topic_review(topic_file: Path, quality: int) -> dict:
    """
    Update a topic file with SM-2 review data
    > 用 SM-2 复习数据更新主题文件

    Args:
        topic_file: Path to the topic JSON file
        quality: Response quality (0-5)

    Returns:
        The updated SM-2 data
    """
    if not topic_file.exists():
        raise FileNotFoundError(f"Topic file not found: {topic_file}")

    with open(topic_file, 'r', encoding='utf-8') as f:
        topic = json.load(f)

    current_sm2 = topic.get("sm2", {
        "easiness_factor": 2.5,
        "repetition": 0,
        "interval": 0
    })

    result = calculate_sm2(
        quality=quality,
        easiness_factor=current_sm2["easiness_factor"],
        repetition=current_sm2["repetition"],
        interval=current_sm2["interval"]
    )

    topic["sm2"] = {
        "easiness_factor": result["easiness_factor"],
        "repetition": result["repetition"],
        "interval": result["interval"]
    }
    topic["next_review"] = result["next_review"]
    topic["last_reviewed"] = date.today().isoformat()

    # Update status based on quality
    if quality >= 4:
        topic["status"] = "solid" if result["repetition"] >= 3 else "learned"
    elif quality >= 3:
        topic["status"] = "learned"
    else:
        topic["status"] = "weak"

    # Record quiz score
    if "quiz_scores" not in topic:
        topic["quiz_scores"] = []
    topic["quiz_scores"].append(quality * 20)  # Convert to 0-100 scale

    with open(topic_file, 'w', encoding='utf-8') as f:
        json.dump(topic, f, indent=2, ensure_ascii=False)

    return result


def get_due_topics(topics_dir: Path) -> list:
    """
    Get all topics due for review today
    > 获取今天需要复习的所有主题

    Args:
        topics_dir: Path to the topics directory

    Returns:
        List of topic dicts that are due for review
    """
    due = []
    today = date.today().isoformat()

    if not topics_dir.exists():
        return due

    for topic_file in topics_dir.glob("*.json"):
        try:
            with open(topic_file, 'r', encoding='utf-8') as f:
                topic = json.load(f)
            next_review = topic.get("next_review", today)
            if next_review <= today:
                topic["_file"] = str(topic_file)
                due.append(topic)
        except (json.JSONDecodeError, KeyError):
            continue

    return sorted(due, key=lambda t: t.get("next_review", today))


def get_review_stats(topics_dir: Path) -> dict:
    """
    Get review statistics across all topics
    > 获取所有主题的复习统计

    Args:
        topics_dir: Path to the topics directory

    Returns:
        Stats dict with counts and averages
    """
    if not topics_dir.exists():
        return {"total": 0, "due": 0, "learned": 0, "solid": 0, "weak": 0,
                "avg_ef": 0, "avg_interval": 0}

    topics = list(topics_dir.glob("*.json"))
    today = date.today().isoformat()
    stats = {"total": 0, "due": 0, "learned": 0, "solid": 0, "weak": 0,
             "avg_ef": 0, "avg_interval": 0}
    ef_sum = 0
    interval_sum = 0

    for topic_file in topics:
        try:
            with open(topic_file, 'r', encoding='utf-8') as f:
                topic = json.load(f)
            stats["total"] += 1
            status = topic.get("status", "learned")
            if status in stats:
                stats[status] += 1
            if topic.get("next_review", today) <= today:
                stats["due"] += 1
            sm2 = topic.get("sm2", {})
            ef_sum += sm2.get("easiness_factor", 2.5)
            interval_sum += sm2.get("interval", 0)
        except (json.JSONDecodeError, KeyError):
            continue

    if stats["total"] > 0:
        stats["avg_ef"] = round(ef_sum / stats["total"], 2)
        stats["avg_interval"] = round(interval_sum / stats["total"], 1)

    return stats


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python spaced_repetition.py <command> [args]")
        print("Commands:")
        print("  due <topics_dir>          - List due topics")
        print("  stats <topics_dir>        - Show review stats")
        print("  update <topic_file> <q>   - Update topic with quality 0-5")
        print("  calc <q> [ef] [rep] [int] - Calculate SM-2 for given params")
        sys.exit(1)

    cmd = sys.argv[1]

    if cmd == "due":
        topics_dir = Path(sys.argv[2])
        due = get_due_topics(topics_dir)
        for t in due:
            print(f"  📖 {t.get('name', 'Unknown')} (due: {t.get('next_review', '?')}, status: {t.get('status', '?')})")
        print(f"\nTotal due: {len(due)}")

    elif cmd == "stats":
        topics_dir = Path(sys.argv[2])
        stats = get_review_stats(topics_dir)
        print(f"📊 Review Stats:")
        for k, v in stats.items():
            print(f"  {k}: {v}")

    elif cmd == "update":
        topic_file = Path(sys.argv[2])
        quality = int(sys.argv[3])
        result = update_topic_review(topic_file, quality)
        print(f"✅ Updated: EF={result['easiness_factor']}, rep={result['repetition']}, interval={result['interval']}d, next={result['next_review']}")

    elif cmd == "calc":
        quality = int(sys.argv[2])
        ef = float(sys.argv[3]) if len(sys.argv) > 3 else 2.5
        rep = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        interval = int(sys.argv[5]) if len(sys.argv) > 5 else 0
        result = calculate_sm2(quality, ef, rep, interval)
        print(f"SM-2 Result: {result}")
