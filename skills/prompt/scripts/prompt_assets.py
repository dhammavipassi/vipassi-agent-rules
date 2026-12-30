#!/usr/bin/env python3
"""Prompt skill asset helper.

Subcommands:
  doctor            Check Agent-Assets layout and module frontmatter.
  inventory         List modules with tier/evidence metadata.
  audit-modules     Emit the E0-E3 evidence ledger.
  validate-artifact Validate a generated prompt artifact (single clean fence).

The script is stdlib-only and reads Agent-Assets; it never writes module bodies.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from pathlib import Path

DEFAULT_ASSETS = Path.home() / "Github_projects/Skill-Studio/Agent-Assets"
INDEX_NAMES = {"通用母版.md", "README.md"}
TIER_A = ["绝对纯净输出", "防幻觉质量控制", "安全护栏", "JSON输出", "结构化Markdown"]
TIER_B = [
    "第一性原理", "隐性知识与默会判断", "多模型选择器", "多角度思维流程",
    "深度思维引擎", "费曼学习法", "认知分析输出骨架", "条件化内容提取",
    "审计级分类", "信息质量审计", "零阻力示例", "南传上座部学者", "叙事编织者",
]
_FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
_TOKEN_RE = re.compile(r"[A-Za-z0-9_一-鿿-]{2,}")
_LIVE_PROMPT_SUBDIRS = (
    ("Guardian-OS", "prompts"),
    ("Guardian-OS", "docs", "standing-sessions"),
    ("Guardian-OS", "docs", "todo-decision"),
    ("内容创作中台", "docs", "content-duty"),
)
EVIDENCE_LOG_CANDIDATES = ["registry/efficacy-log.jsonl", "evals/efficacy-log.jsonl"]


def _parse_fence_line(line: str) -> tuple[str, int, str] | None:
    m = _FENCE_RE.match(line.rstrip("\r"))
    if not m:
        return None
    marker, info = m.group(1), m.group(2).strip()
    char = marker[0]
    if char == "`" and "`" in info:
        return None
    return char, len(marker), info


def _step_open_fence(
    line: str, open_char: str, open_len: int, nested_depth: int, buf: list[str]
) -> tuple[bool, int]:
    parsed = _parse_fence_line(line)
    if parsed is not None:
        ch, cnt, info = parsed
        if ch == open_char and cnt >= open_len and info == "":
            if nested_depth > 0:
                buf.append(line)
                return False, nested_depth - 1
            return True, 0
        if open_char == "`" and ch == "`" and cnt == open_len and info != "":
            buf.append(line)
            return False, nested_depth + 1
    buf.append(line)
    return False, nested_depth


def split_fenced_artifact(text: str) -> tuple[list[str], bool, str]:
    """Split markdown into top-level fenced blocks (preserving nested fences) and outside text."""
    blocks: list[str] = []
    outside_lines: list[str] = []
    open_char = ""
    open_len = 0
    nested_depth = 0
    buf: list[str] = []
    for line in text.splitlines():
        if not open_char:
            parsed = _parse_fence_line(line)
            if parsed is not None:
                open_char, open_len, _ = parsed
                nested_depth = 0
                buf = []
                continue
            outside_lines.append(line)
            continue
        closed, nested_depth = _step_open_fence(line, open_char, open_len, nested_depth, buf)
        if closed:
            blocks.append("\n".join(buf))
            open_char = ""
            open_len = 0
            buf = []
    return blocks, bool(open_char), "\n".join(outside_lines)


def _build_alias_map(stems_or_records: set[str] | list[dict]) -> dict[str, str]:
    alias_map: dict[str, str] = {}
    if isinstance(stems_or_records, set):
        for stem in stems_or_records:
            alias_map[stem] = stem
            alias_map[stem.lower()] = stem
        return alias_map
    for record in stems_or_records:
        stem = record["stem"]
        for key in (stem, record.get("id", "")):
            if key:
                alias_map[key] = stem
                alias_map[key.lower()] = stem
    return alias_map


def _reference_roots(assets: Path, extra_roots: list[Path] | None) -> list[Path]:
    roots = [assets / "Production", assets / "Workbench"]
    live = assets.parent / "skills"
    if live.is_dir():
        roots.extend(path for path in live.glob("*/prompts") if path.is_dir())
    if extra_roots is not None:
        roots.extend(extra_roots)
    elif assets.parent.name == "Skill-Studio":
        workspace = assets.parent.parent
        for parts in _LIVE_PROMPT_SUBDIRS:
            candidate = workspace.joinpath(*parts)
            if candidate.is_dir():
                roots.append(candidate)
    return roots


def reference_index(
    assets: Path,
    stems_or_records: set[str] | list[dict],
    *,
    extra_roots: list[Path] | None = None,
) -> dict[str, int]:
    """Count exact stem/id references across Production, Workbench, live skills, and live repos."""
    alias_map = _build_alias_map(stems_or_records)
    counts: dict[str, int] = {}
    for root in _reference_roots(assets, extra_roots):
        if not root.is_dir():
            continue
        for path in root.rglob("*.md"):
            text = path.read_text(encoding="utf-8", errors="ignore")
            for match in _TOKEN_RE.findall(text):
                stem = alias_map.get(match) or alias_map.get(match.lower())
                if stem:
                    counts[stem] = counts.get(stem, 0) + 1
    return counts


def assets_root(value: str | None) -> Path:
    if value:
        return Path(value).expanduser().resolve()
    return Path(os.environ.get("PROMPT_ASSET_ROOT", str(DEFAULT_ASSETS))).expanduser().resolve()


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    data: dict[str, str] = {}
    for raw in text[4:end].splitlines():
        if not raw.strip() or raw.startswith((" ", "\t", "#", "-")):
            continue
        if ":" not in raw:
            continue
        key, value = raw.split(":", 1)
        data[key.strip()] = value.strip().strip("'\"")
    return data


def is_index_file(path: Path) -> bool:
    return path.name.endswith("-Index.md") or path.name.endswith("-索引.md") or path.name in INDEX_NAMES


def module_files(assets: Path) -> list[Path]:
    root = assets / "Modules"
    if not root.is_dir():
        return []
    return sorted(
        p
        for p in root.rglob("*.md")
        if not is_index_file(p)
        and not p.name.startswith("_")
        and not any(part.startswith("_") for part in p.relative_to(root).parts)
    )


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def tier_for(stem: str, status: str) -> str:
    if stem in TIER_A:
        return "A-invariant"
    if stem in TIER_B and status == "active":
        return "B-provisional"
    if status == "active":
        return "B-active"
    return "C-draft"


def scan_modules(assets: Path) -> list[dict]:
    records = []
    for path in module_files(assets):
        text = path.read_text(encoding="utf-8", errors="ignore")
        fm = parse_frontmatter(text)
        rel = path.relative_to(assets).as_posix()
        parts = rel.split("/")
        category = parts[1] if len(parts) > 2 else "General"
        stem = path.stem
        records.append({
            "id": fm.get("id", stem),
            "id_present": bool(fm.get("id")),
            "stem": stem,
            "path": rel,
            "title": stem,
            "type": fm.get("type", "missing"),
            "category": category,
            "fm_category": fm.get("category", "missing"),
            "status": fm.get("status", "missing"),
            "execution": fm.get("execution", "missing"),
            "version": fm.get("version", "missing"),
            "applicable_to": fm.get("applicable-to", ""),
            "tier": tier_for(stem, fm.get("status", "missing")),
            "sha256": sha256(path),
            "lines": text.count("\n") + 1,
        })
    return records


def load_efficacy(assets: Path) -> list[dict]:
    for rel in EVIDENCE_LOG_CANDIDATES:
        path = assets / rel
        if not path.is_file():
            continue
        entries = []
        for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                entries.append(json.loads(line))
            except json.JSONDecodeError:
                continue
        return entries
    return []


def reference_index(assets: Path, stems: set[str]) -> dict[str, int]:
    """Count exact stem references in Production, Workbench, and live skill prompts."""
    roots = [assets / "Production", assets / "Workbench"]
    live = assets.parent / "skills"
    if live.is_dir():
        roots.extend(path for path in live.glob("*/prompts") if path.is_dir())
    counts: dict[str, int] = {}
    for root in roots:
        if not root.is_dir():
            continue
        for path in root.rglob("*.md"):
            text = path.read_text(encoding="utf-8", errors="ignore")
            for match in re.findall(r"[A-Za-z0-9_一-鿿-]{2,}", text):
                if match in stems:
                    counts[match] = counts.get(match, 0) + 1
    return counts


def evidence_for(record: dict, refs: dict[str, int], efficacy: list[dict]) -> tuple[str, str]:
    stem = record["stem"]
    total = refs.get(stem, 0)
    effective = next(
        (entry for entry in efficacy
         if entry.get("module") == stem and entry.get("verdict") == "effective"
         and (not entry.get("sha256") or entry["sha256"] == record["sha256"])),
        None,
    )
    if effective and total >= 2:
        return "E3", "E2 + 2+ production references"
    if effective:
        return "E2", "effective A/B receipt"
    if total:
        return "E1", f"{total} references (provisional)"
    return "E0", "no references outside index"


def _counts(records: list[dict], key: str, values: tuple[str, ...]) -> dict[str, int]:
    return {value: sum(1 for record in records if record.get(key) == value) for value in values}


def _missing_fields(records: list[dict]) -> list[str]:
    missing = []
    for record in records:
        checks = {
            "type": record["type"],
            "status": record["status"],
            "id": "ok" if record["id_present"] else "missing",
            "version": record["version"],
            "category": record["fm_category"],
        }
        missing.extend(f"{record['path']}:{name}" for name, value in checks.items() if value == "missing")
    return missing


def _duplicate_ids(records: list[dict]) -> dict[str, list[str]]:
    grouped: dict[str, list[str]] = {}
    for record in records:
        grouped.setdefault(record["id"], []).append(record["path"])
    return {key: value for key, value in grouped.items() if len(value) > 1}


def _doctor_warnings(assets: Path) -> list[str]:
    warnings = []
    if (assets / "Prompt工厂总索引.md").exists():
        warnings.append("Prompt工厂总索引.md exists; canonical master index is 主索引.md")
    handbook = assets / "提示词工程手册.md"
    if handbook.is_file():
        text = handbook.read_text(encoding="utf-8", errors="ignore")
        warnings.extend(
            f"handbook still references {token}"
            for token in ("Prompt工厂总索引.md", "~/.codex/skills/", "Archives/")
            if token in text
        )
    master = assets / "Modules/通用母版.md"
    if master.is_file():
        data = parse_frontmatter(master.read_text(encoding="utf-8", errors="ignore"))
        if not data.get("id") or not data.get("status"):
            warnings.append("通用母版.md frontmatter missing id/status")
    return warnings


def doctor(assets: Path) -> dict:
    required = ["提示词工程手册.md", "主索引.md", "Modules", "Workbench", "Production"]
    failures = [name for name in required if not (assets / name).exists()]
    records = scan_modules(assets)
    duplicates = _duplicate_ids(records)
    return {
        "assets_root": str(assets),
        "module_count": len(records),
        "active": _counts(records, "status", ("active",))["active"],
        "draft": _counts(records, "status", ("draft",))["draft"],
        "missing_execution": _counts(records, "execution", ("missing",))["missing"],
        "missing_fields": _missing_fields(records),
        "duplicate_ids": duplicates,
        "failures": failures,
        "warnings": _doctor_warnings(assets),
        "ok": not failures and not duplicates,
    }


def _attach_evidence(records: list[dict], assets: Path) -> dict[str, int]:
    refs = reference_index(assets, records)
    efficacy = load_efficacy(assets)
    for record in records:
        level, reason = evidence_for(record, refs, efficacy)
        record["evidence"] = level
        record["evidence_reason"] = reason
    return refs


def inventory(assets: Path, query: str | None, top: int | None, tier: str | None) -> list[dict]:
    records = scan_modules(assets)
    refs = _attach_evidence(records, assets)
    tier_rank = {"A-invariant": 0, "B-provisional": 1, "B-active": 2, "C-draft": 3}
    evidence_rank = {"E3": 0, "E2": 1, "E1": 2, "E0": 3}
    records.sort(key=lambda r: (tier_rank.get(r["tier"], 9), evidence_rank.get(r["evidence"], 9), -refs.get(r["stem"], 0), r["path"]))
    if query:
        needle = query.lower()
        records = [r for r in records if needle in r["stem"].lower() or needle in r["path"].lower()]
    if tier:
        wanted = {"A": "A-invariant", "B": "B-provisional", "C": "C-draft"}.get(tier.upper(), tier)
        records = [r for r in records if r["tier"] == wanted]
    if top:
        records = records[:top]
    return records


def audit_modules(assets: Path) -> dict:
    records = scan_modules(assets)
    refs = _attach_evidence(records, assets)
    return {
        "assets_root": str(assets),
        "module_count": len(records),
        "status_counts": _counts(records, "status", ("active", "draft", "missing")),
        "missing_execution": _counts(records, "execution", ("missing",))["missing"],
        "evidence_counts": _counts(records, "evidence", ("E0", "E1", "E2", "E3")),
        "tier_counts": _counts(records, "tier", ("A-invariant", "B-provisional", "B-active", "C-draft")),
        "reference_counts": refs,
        "modules": records,
    }


def _parse_ledger_token(raw: str) -> tuple[str, str | None] | None:
    cleaned = raw.strip().strip("`").strip()
    if not cleaned:
        return None
    low = cleaned.lower()
    if low in ("id@version", "id", "模块") or set(cleaned) <= {"-", ":", " "}:
        return None
    if "@" in cleaned:
        name, ver = cleaned.split("@", 1)
        return name.strip(), ver.strip() or None
    return cleaned, None


def _parse_ledger_line(stripped: str) -> tuple[str, str | None] | None:
    if stripped.startswith("|"):
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        return _parse_ledger_token(cells[0]) if cells else None
    if stripped.startswith(("- ", "* ")):
        body = stripped[2:].strip()
        m = re.match(r"`([^`]+)`", body)
        head = m.group(1) if m else re.split(r"[→|：:（(]", body, maxsplit=1)[0]
        return _parse_ledger_token(head)
    return None


def _extract_ledger_entries(outside: str) -> list[tuple[str, str | None]]:
    entries: list[tuple[str, str | None]] = []
    in_section = False
    saw_entry = False
    for raw in outside.splitlines():
        stripped = raw.strip()
        if not in_section:
            if "模块账本" in stripped:
                in_section = True
            continue
        if not stripped:
            continue
        if stripped.startswith(("#", "---")):
            break
        if stripped.startswith(("|", "- ", "* ")):
            item = _parse_ledger_line(stripped)
            if item is not None:
                entries.append(item)
                saw_entry = True
            continue
        if saw_entry:
            break
    return entries


def _check_ledger_modules(
    entries: list[tuple[str, str | None]], assets_dir: Path
) -> tuple[list[str], list[str]]:
    if not entries or not (assets_dir / "Modules").is_dir():
        return [], []
    lookup: dict[str, dict] = {}
    for record in scan_modules(assets_dir):
        lookup[record["stem"].lower()] = record
        lookup[record["id"].lower()] = record
    failures: list[str] = []
    warnings: list[str] = []
    for name, declared_ver in entries:
        rec = lookup.get(name.lower())
        if rec is None:
            failures.append(f"unknown module in ledger: {name}")
            continue
        actual_ver = rec.get("version", "missing")
        if declared_ver and actual_ver != "missing" and declared_ver != actual_ver:
            warnings.append(f"module version drift in ledger: {name}@{declared_ver} (asset is {actual_ver})")
    return failures, warnings


def _check_required_sections(block: str, outside: str) -> list[str]:
    failures: list[str] = []
    is_module_layer = "模式：模块层" in outside or "共享地基模块层" in outside
    if is_module_layer:
        if "输出" not in block:
            failures.append("prompt block missing 输出")
        if not any(token in block for token in ("约束", "铁律", "红线", "任务", "执行步骤", "契约")):
            failures.append("prompt block missing 约束/铁律/红线/任务/执行步骤/契约")
        return failures
    for token in ("角色", "输出"):
        if token not in block:
            failures.append(f"prompt block missing {token}")
    if not any(token in block for token in ("约束", "任务", "执行步骤")):
        failures.append("prompt block missing 约束/任务/执行步骤")
    return failures


def validate_artifact(path: Path, *, assets: Path | None = None) -> dict:
    text = path.read_text(encoding="utf-8", errors="ignore")
    fences, unclosed, outside = split_fenced_artifact(text)
    failures: list[str] = []
    if unclosed:
        failures.append("unclosed fenced prompt block")
    if len(fences) != 1:
        failures.append(f"expected exactly one fenced prompt block, found {len(fences)}")
    block = fences[0] if len(fences) == 1 else ""
    if len(block.strip()) < 100:
        failures.append("prompt block is too short (<100 chars)")
    failures.extend(_check_required_sections(block, outside))
    for marker in ("【模式", "【模块", "【假设"):
        if marker in block:
            failures.append(f"metadata marker inside prompt block: {marker}")
    if "[[" in block:
        failures.append("WikiLink inside prompt block; expand to plain text")
    if not any(token in outside for token in ("模式", "假设", "模块")):
        failures.append("metadata outside the prompt block is missing")
    entries = _extract_ledger_entries(outside)
    resolved_assets = assets if assets is not None else assets_root(None)
    ledger_failures, warnings = _check_ledger_modules(entries, resolved_assets)
    failures.extend(ledger_failures)
    return {
        "artifact": str(path),
        "ok": not failures,
        "failures": failures,
        "warnings": warnings,
        "ledger_modules": [name for name, _ in entries],
    }


def emit(payload: dict, as_json: bool) -> None:
    if as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return
    for key, value in payload.items():
        if isinstance(value, list) and len(value) > 12:
            print(f"{key}: {len(value)} items")
        elif isinstance(value, dict) and len(value) > 12:
            print(f"{key}: {len(value)} keys")
        else:
            print(f"{key}: {value}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Prompt skill asset helper")
    sub = parser.add_subparsers(dest="command", required=True)

    doctor_parser = sub.add_parser("doctor", help="check Agent-Assets layout")
    doctor_parser.add_argument("--assets-root")
    doctor_parser.add_argument("--json", action="store_true")

    inventory_parser = sub.add_parser("inventory", help="list modules")
    inventory_parser.add_argument("--assets-root")
    inventory_parser.add_argument("--query")
    inventory_parser.add_argument("--top", type=int)
    inventory_parser.add_argument("--tier")
    inventory_parser.add_argument("--json", action="store_true")

    audit_parser = sub.add_parser("audit-modules", help="emit evidence ledger")
    audit_parser.add_argument("--assets-root")
    audit_parser.add_argument("--json", action="store_true")
    audit_parser.add_argument("--output")

    validate_parser = sub.add_parser("validate-artifact", help="lint a generated prompt")
    validate_parser.add_argument("artifact")
    validate_parser.add_argument("--assets-root")
    validate_parser.add_argument("--json", action="store_true")

    args = parser.parse_args()
    if args.command == "doctor":
        payload = doctor(assets_root(args.assets_root))
        emit(payload, args.json)
        raise SystemExit(0 if payload["ok"] else 1)
    if args.command == "inventory":
        payload = inventory(assets_root(args.assets_root), args.query, args.top, args.tier)
        if args.json:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        else:
            for record in payload:
                print(f"{record['tier']}\t{record['evidence']}\t{record['status']}\t{record['path']}")
        return
    if args.command == "audit-modules":
        payload = audit_modules(assets_root(args.assets_root))
        if args.output:
            Path(args.output).write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        emit(payload, args.json)
        return
    if args.command == "validate-artifact":
        target_assets = assets_root(args.assets_root) if args.assets_root else None
        payload = validate_artifact(Path(args.artifact), assets=target_assets)
        emit(payload, args.json)
        raise SystemExit(0 if payload["ok"] else 1)


if __name__ == "__main__":
    main()
