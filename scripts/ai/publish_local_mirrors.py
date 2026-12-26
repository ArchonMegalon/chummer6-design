#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from collections import Counter
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = REPO_ROOT / "products" / "chummer" / "sync" / "sync-manifest.yaml"
ARCHITECTURE_SOURCE = "products/chummer/ARCHITECTURE.md"
OWNERSHIP_RECEIPT = ".architecture-source.json"


def _ownership_statement(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    headings = list(re.finditer(r"^###[ \t]+Rule 5\b[^\n]*$", text, re.MULTILINE))
    if len(headings) != 1:
        raise ValueError(f"expected_one_rule_5:{path}")
    heading = headings[0]
    following = re.search(r"^#{1,3}[ \t]+", text[heading.end():], re.MULTILINE)
    end = heading.end() + following.start() if following else len(text)
    if not text[heading.end():end].strip():
        raise ValueError(f"empty_rule_5:{path}")
    # Line wrapping and whitespace are not ownership changes.
    return " ".join(text[heading.start():end].split())


def _statement_digest(statement: str) -> str:
    return hashlib.sha256(statement.encode("utf-8")).hexdigest()


def _sync_ownership_receipt(source: Path, destination: Path, *, write: bool) -> bool:
    receipt = {
        "schema_version": 1,
        "source": ARCHITECTURE_SOURCE,
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "rule_5_sha256": _statement_digest(_ownership_statement(source)),
    }
    content = (json.dumps(receipt, indent=2, sort_keys=True) + "\n").encode("utf-8")
    if destination.is_symlink():
        raise ValueError(f"symlink_ownership_receipt:{destination}")
    if destination.exists() and destination.read_bytes() == content:
        return False
    if write:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(content)
    return True


def _dedupe_paths(paths: list[Path]) -> list[Path]:
    seen: set[str] = set()
    unique: list[Path] = []
    for path in paths:
        normalized = str(path.expanduser())
        if normalized in seen:
            continue
        seen.add(normalized)
        unique.append(Path(normalized))
    return unique


def _repo_root_override_var(repo_name: str) -> str:
    return f"{repo_name.upper().replace('-', '_')}_REPO_ROOT"


def _local_repo_base_candidates(manifest: dict[str, object], repo_base: Path | None) -> list[Path]:
    candidates: list[Path] = []
    if repo_base is not None:
        candidates.append(repo_base.expanduser())
    shared_base = os.environ.get("CHUMMER_REPO_BASE")
    if shared_base:
        candidates.append(Path(shared_base).expanduser())
    candidates.extend(
        (
            Path("/docker/chummercomplete"),
            Path("/docker"),
            Path("/docker/fleet/repos"),
        )
    )

    configured = manifest.get("local_repo_base_candidates") or []
    if configured and not isinstance(configured, list):
        raise ValueError("sync_manifest_local_repo_base_candidates_not_list")
    for item in configured:
        raw = str(item or "").strip()
        if not raw:
            continue
        path = Path(raw).expanduser()
        if not path.is_absolute():
            path = (REPO_ROOT / path).resolve()
        candidates.append(path)
    return _dedupe_paths(candidates)


def _repo_aliases(manifest: dict[str, object], repo_name: str) -> list[str]:
    alias_table = manifest.get("repo_root_aliases") or {}
    if alias_table and not isinstance(alias_table, dict):
        raise ValueError("sync_manifest_repo_root_aliases_not_object")
    values = alias_table.get(repo_name) if isinstance(alias_table, dict) else None
    if values is None:
        return [repo_name]
    if not isinstance(values, list):
        raise ValueError(f"sync_manifest_repo_aliases_not_list:{repo_name}")
    aliases = [str(item or "").strip() for item in values if str(item or "").strip()]
    return aliases or [repo_name]


def _candidate_repo_roots(manifest: dict[str, object], repo_name: str, repo_base: Path | None) -> list[Path]:
    candidates: list[Path] = []

    override = os.environ.get(_repo_root_override_var(repo_name))
    if override:
        candidates.append(Path(override).expanduser())

    for base in _local_repo_base_candidates(manifest, repo_base):
        for alias in _repo_aliases(manifest, repo_name):
            candidates.append(base / alias)
    return _dedupe_paths(candidates)


def _resolve_repo_root(manifest: dict[str, object], repo_name: str, repo_base: Path | None) -> tuple[Path | None, list[Path]]:
    candidates = _candidate_repo_roots(manifest, repo_name, repo_base)
    for candidate in candidates:
        if candidate.exists():
            return candidate, candidates
    return None, candidates


def _load_manifest(path: Path) -> dict[str, object]:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise ValueError("sync_manifest_not_object")
    return data


def _expand_product_sources(manifest: dict[str, object], mirror: dict[str, object]) -> list[str]:
    group_table = manifest.get("product_source_groups") or {}
    if group_table and not isinstance(group_table, dict):
        raise ValueError("sync_manifest_product_source_groups_not_object")

    expanded: list[str] = []
    for group_name in mirror.get("product_groups") or []:
        group_items = group_table.get(group_name) if isinstance(group_table, dict) else None
        if not isinstance(group_items, list):
            raise ValueError(f"sync_manifest_product_group_not_list:{group_name}")
        expanded.extend(str(item or "").strip() for item in group_items)

    explicit_sources = mirror.get("product_sources") or mirror.get("sources") or []
    if explicit_sources and not isinstance(explicit_sources, list):
        raise ValueError("sync_manifest_product_sources_not_list")
    expanded.extend(str(item or "").strip() for item in explicit_sources)

    ordered_sources: list[str] = []
    seen: set[str] = set()
    for source in expanded:
        if not source or source in seen:
            continue
        seen.add(source)
        ordered_sources.append(source)
    return ordered_sources


def _relative_product_target(source_rel: str, duplicate_basenames: set[str], product_target: str) -> Path:
    source_path = Path(source_rel)
    parts = list(source_path.parts)
    if len(parts) >= 2 and parts[0] == "products" and parts[1] == "chummer":
        relative_source = Path(*parts[2:])
    elif source_path.name in duplicate_basenames:
        relative_source = source_path
    else:
        relative_source = Path(source_path.name)
    return Path(product_target) / relative_source


def _copy_file(source: Path, destination: Path, *, write: bool) -> bool:
    if destination.exists() and source.read_bytes() == destination.read_bytes():
        return False
    if write:
        if destination.is_symlink() and not destination.exists():
            destination.unlink()
        destination.parent.mkdir(parents=True, exist_ok=True)
        try:
            shutil.copyfile(source, destination)
        except FileNotFoundError:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
    return True


def _prune_stale_product_files(product_root: Path, expected_rel_paths: set[Path], *, write: bool) -> list[Path]:
    removed: list[Path] = []
    if not product_root.exists():
        return removed
    for path in sorted((item for item in product_root.rglob("*") if item.is_file()), reverse=True):
        rel_path = path.relative_to(product_root)
        if rel_path in expected_rel_paths:
            continue
        removed.append(rel_path)
        if write:
            path.unlink()
    if write:
        for path in sorted((item for item in product_root.rglob("*") if item.is_dir()), reverse=True):
            try:
                path.rmdir()
            except OSError:
                continue
    return removed


def check_ownership(*, repo_base: Path | None, repo_filter: str = "") -> int:
    """Verify Rule 5 only; never publish, prune, or require legacy receipts.

    Approved divergences may be recorded in the manifest's
    ownership_check_exceptions map as repo id -> non-empty reason. They apply
    only to this check, not to normal publication or whole-file parity.
    """
    manifest = _load_manifest(MANIFEST_PATH)
    mirrors = manifest.get("mirrors") or []
    if not isinstance(mirrors, list):
        raise ValueError("sync_manifest_mirrors_not_list")
    if any(not isinstance(mirror, dict) or not str(mirror.get("repo") or "").strip() for mirror in mirrors):
        raise ValueError("invalid_mirror_identity")

    exceptions = manifest.get("ownership_check_exceptions", {})
    if not isinstance(exceptions, dict):
        raise ValueError("sync_manifest_ownership_check_exceptions_not_object")
    repo_names = {str(mirror.get("repo") or "").strip() for mirror in mirrors}
    for repo, reason in exceptions.items():
        if repo not in repo_names or not isinstance(reason, str) or not reason.strip():
            raise ValueError(f"invalid_ownership_check_exception:{repo}")
    repo_filter = str(repo_filter or "").strip()
    if repo_filter and repo_filter not in repo_names:
        print(f"unknown repo filter: {repo_filter}", file=sys.stderr)
        return 2

    try:
        canonical_statement = _ownership_statement(REPO_ROOT / ARCHITECTURE_SOURCE)
    except (OSError, UnicodeError, ValueError) as error:
        print(f"canonical_ownership_invalid: {error}", file=sys.stderr)
        return 1
    expected_digest = _statement_digest(canonical_statement)
    checked = excepted = failures = 0
    for mirror in mirrors:
        repo_name = str(mirror.get("repo") or "").strip()
        if repo_filter and repo_name != repo_filter:
            continue
        sources = _expand_product_sources(manifest, mirror)
        if ARCHITECTURE_SOURCE not in sources:
            if repo_filter:
                print(f"ownership_source_not_configured: {repo_name}", file=sys.stderr)
                return 2
            continue
        if repo_name in exceptions:
            excepted += 1
            print(f"[{repo_name}] ownership=excepted reason={exceptions[repo_name].strip()}")
            continue
        checked += 1
        repo_root, candidates = _resolve_repo_root(manifest, repo_name, repo_base)
        if repo_root is None:
            failures += 1
            print(f"[{repo_name}] ownership_missing_repo: checked {', '.join(map(str, candidates))}", file=sys.stderr)
            continue
        product_target = str(mirror.get("product_target") or mirror.get("target") or ".codex-design/product").strip()
        duplicates = {name for name, count in Counter(Path(source).name for source in sources).items() if count > 1}
        target = repo_root / _relative_product_target(ARCHITECTURE_SOURCE, duplicates, product_target)
        receipt_path = repo_root / product_target / OWNERSHIP_RECEIPT
        try:
            if _ownership_statement(target) != canonical_statement:
                raise ValueError(f"rule_5_mismatch:{target}")
            if receipt_path.is_symlink():
                raise ValueError(f"symlink_ownership_receipt:{receipt_path}")
            if receipt_path.exists():
                receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
                # The full source digest is available to whole-file consumers.
                # This focused check permits changes outside Rule 5.
                if (
                    not isinstance(receipt, dict)
                    or receipt.get("schema_version") != 1
                    or receipt.get("source") != ARCHITECTURE_SOURCE
                    or receipt.get("rule_5_sha256") != expected_digest
                    or not isinstance(receipt.get("source_sha256"), str)
                    or not re.fullmatch(r"[0-9a-f]{64}", receipt["source_sha256"])
                ):
                    raise ValueError(f"invalid_ownership_receipt:{receipt_path}")
        except (OSError, UnicodeError, ValueError) as error:
            failures += 1
            print(f"[{repo_name}] ownership_drift: {error}", file=sys.stderr)
            continue
        print(f"[{repo_name}] ownership=ok receipt={'present' if receipt_path.exists() else 'legacy'}")
    if not (checked or excepted):
        print("ownership_source_not_configured", file=sys.stderr)
        return 2
    print(f"ownership_summary: checked={checked} excepted={excepted} failures={failures} mode=read-only")
    return 1 if failures else 0


def publish_mirrors(
    *,
    write: bool,
    prune: bool,
    repo_base: Path | None,
    repo_filter: str = "",
    source_filters: tuple[str, ...] = (),
) -> int:
    manifest = _load_manifest(MANIFEST_PATH)
    mirrors = manifest.get("mirrors") or []
    if not isinstance(mirrors, list):
        raise ValueError("sync_manifest_mirrors_not_list")

    normalized_repo_filter = str(repo_filter or "").strip()
    normalized_source_filters = tuple(dict.fromkeys(str(item or "").strip() for item in source_filters if str(item or "").strip()))
    if normalized_source_filters and prune:
        raise ValueError("source_filtered_publish_requires_no_prune")
    configured_sources = {
        source
        for mirror in mirrors
        if isinstance(mirror, dict)
        for source in _expand_product_sources(manifest, mirror)
    }
    unknown_source_filters = sorted(set(normalized_source_filters) - configured_sources)
    if unknown_source_filters:
        raise ValueError(f"source_filters_not_in_manifest:{','.join(unknown_source_filters)}")
    matched_repo_filter = not normalized_repo_filter
    missing_repos: list[tuple[str, str, list[Path]]] = []
    changed_count = 0
    removed_count = 0

    for mirror in mirrors:
        if not isinstance(mirror, dict):
            continue
        repo_name = str(mirror.get("repo") or "").strip()
        if normalized_repo_filter and repo_name != normalized_repo_filter:
            continue
        matched_repo_filter = True
        repo_root, candidates = _resolve_repo_root(manifest, repo_name, repo_base)
        if repo_root is None:
            missing_repos.append((repo_name or "<missing>", _repo_root_override_var(repo_name), candidates))
            continue

        product_target = str(mirror.get("product_target") or mirror.get("target") or ".codex-design/product").strip()
        product_sources = _expand_product_sources(manifest, mirror)
        if normalized_source_filters:
            product_sources = [source for source in product_sources if source in normalized_source_filters]
        duplicate_basenames = {
            name
            for name, count in Counter(Path(source).name for source in product_sources).items()
            if count > 1
        }
        expected_product_rel_paths: set[Path] = set()
        mirror_changed: list[str] = []
        mirror_removed: list[str] = []

        for source_rel in product_sources:
            source = REPO_ROOT / source_rel
            if not source.is_file():
                continue
            target_rel = _relative_product_target(source_rel, duplicate_basenames, product_target)
            destination = repo_root / target_rel
            expected_product_rel_paths.add(target_rel.relative_to(product_target))
            if _copy_file(source, destination, write=write):
                mirror_changed.append(str(target_rel))
            if source_rel == ARCHITECTURE_SOURCE:
                receipt_rel = Path(product_target) / OWNERSHIP_RECEIPT
                expected_product_rel_paths.add(Path(OWNERSHIP_RECEIPT))
                if _sync_ownership_receipt(source, repo_root / receipt_rel, write=write):
                    mirror_changed.append(str(receipt_rel))

        repo_source = "" if normalized_source_filters else str(mirror.get("repo_source") or "").strip()
        if repo_source:
            source = REPO_ROOT / repo_source
            destination = repo_root / str(mirror.get("repo_target") or ".codex-design/repo/IMPLEMENTATION_SCOPE.md").strip()
            if source.is_file() and _copy_file(source, destination, write=write):
                mirror_changed.append(str(destination.relative_to(repo_root)))

        review_source = "" if normalized_source_filters else str(mirror.get("review_source") or "").strip()
        if review_source:
            source = REPO_ROOT / review_source
            destination = repo_root / str(mirror.get("review_target") or ".codex-design/review/REVIEW_CONTEXT.md").strip()
            if source.is_file() and _copy_file(source, destination, write=write):
                mirror_changed.append(str(destination.relative_to(repo_root)))

        if prune:
            product_root = repo_root / product_target
            removed = _prune_stale_product_files(product_root, expected_product_rel_paths, write=write)
            mirror_removed.extend(str(Path(product_target) / rel) for rel in removed)

        changed_count += len(mirror_changed)
        removed_count += len(mirror_removed)

        print(f"[{repo_name}] changed={len(mirror_changed)} removed={len(mirror_removed)}")
        for rel in mirror_changed:
            print(f"  update {rel}")
        for rel in mirror_removed:
            print(f"  remove {rel}")

    if normalized_repo_filter and not matched_repo_filter:
        print(f"unknown repo filter: {normalized_repo_filter}", file=sys.stderr)
        return 2

    if missing_repos:
        print("missing repos:", file=sys.stderr)
        for repo_name, env_var, candidates in missing_repos:
            checked = ", ".join(str(path) for path in candidates)
            print(f"  {repo_name}: set {env_var} or CHUMMER_REPO_BASE; checked {checked}", file=sys.stderr)
        return 1

    print(f"summary: changed={changed_count} removed={removed_count} mode={'write' if write else 'check'} prune={prune}")
    if not write and (changed_count or removed_count):
        print(
            f"mirror_drift_detected: changed={changed_count} removed={removed_count}",
            file=sys.stderr,
        )
        return 1
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Publish repo-local `.codex-design` mirrors from the canonical Chummer design manifest.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--check",
        action="store_true",
        help="Report drift without writing mirror targets and exit non-zero if mirror parity is broken.",
    )
    mode.add_argument(
        "--check-ownership",
        action="store_true",
        help="Compare Rule 5 in each configured mirror with the canonical design without updating any files.",
    )
    parser.add_argument("--no-prune", action="store_true", help="Do not remove stale mirrored product files that are no longer in the manifest.")
    parser.add_argument("--repo-base", type=Path, help="Optional base directory containing sibling repos under canonical or legacy local names.")
    parser.add_argument("--repo", default="", help="Optional repo id from sync-manifest.yaml to publish/check in isolation.")
    parser.add_argument(
        "--source",
        action="append",
        default=[],
        help="Publish/check only this exact manifest source path; repeat as needed and combine with --no-prune.",
    )
    args = parser.parse_args()
    if args.check_ownership:
        if args.source:
            parser.error("--check-ownership selects ARCHITECTURE.md Rule 5 and cannot be combined with --source")
        return check_ownership(repo_base=args.repo_base, repo_filter=args.repo)
    return publish_mirrors(
        write=not args.check,
        prune=not args.no_prune,
        repo_base=args.repo_base,
        repo_filter=str(args.repo or "").strip(),
        source_filters=tuple(args.source),
    )


if __name__ == "__main__":
    raise SystemExit(main())
