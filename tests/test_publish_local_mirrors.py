from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from pathlib import Path

import pytest
import yaml


MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "ai" / "publish_local_mirrors.py"
SPEC = importlib.util.spec_from_file_location("publish_local_mirrors", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise ImportError(f"Unable to load {MODULE_PATH}")
publisher = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = publisher
SPEC.loader.exec_module(publisher)


def fixture_tree(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> tuple[Path, Path]:
    design = tmp_path / "design"
    target = tmp_path / "target"
    (design / "products" / "chummer" / "sync").mkdir(parents=True)
    (design / "products" / "chummer" / "ONE.md").write_text("one-new\n", encoding="utf-8")
    (design / "products" / "chummer" / "TWO.md").write_text("two-new\n", encoding="utf-8")
    manifest = {
        "product_source_groups": {
            "base": ["products/chummer/ONE.md", "products/chummer/TWO.md"],
        },
        "mirrors": [
            {
                "repo": "target-repo",
                "product_target": ".codex-design/product",
                "product_groups": ["base"],
            }
        ],
    }
    manifest_path = design / "products" / "chummer" / "sync" / "sync-manifest.yaml"
    manifest_path.write_text(yaml.safe_dump(manifest), encoding="utf-8")
    mirror_root = target / ".codex-design" / "product"
    mirror_root.mkdir(parents=True)
    (mirror_root / "ONE.md").write_text("one-old\n", encoding="utf-8")
    (mirror_root / "TWO.md").write_text("two-old\n", encoding="utf-8")
    (mirror_root / "UNRELATED.md").write_text("keep\n", encoding="utf-8")
    monkeypatch.setattr(publisher, "REPO_ROOT", design)
    monkeypatch.setattr(publisher, "MANIFEST_PATH", manifest_path)
    monkeypatch.setenv("TARGET_REPO_REPO_ROOT", str(target))
    return design, target


def test_source_filtered_publish_updates_only_named_source(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _, target = fixture_tree(tmp_path, monkeypatch)
    result = publisher.publish_mirrors(
        write=True,
        prune=False,
        repo_base=None,
        source_filters=("products/chummer/ONE.md",),
    )
    mirror = target / ".codex-design" / "product"
    assert result == 0
    assert (mirror / "ONE.md").read_text(encoding="utf-8") == "one-new\n"
    assert (mirror / "TWO.md").read_text(encoding="utf-8") == "two-old\n"
    assert (mirror / "UNRELATED.md").read_text(encoding="utf-8") == "keep\n"


def test_source_filtered_publish_rejects_prune_and_unknown_sources(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    fixture_tree(tmp_path, monkeypatch)
    with pytest.raises(ValueError, match="requires_no_prune"):
        publisher.publish_mirrors(
            write=True,
            prune=True,
            repo_base=None,
            source_filters=("products/chummer/ONE.md",),
        )
    with pytest.raises(ValueError, match="source_filters_not_in_manifest"):
        publisher.publish_mirrors(
            write=True,
            prune=False,
            repo_base=None,
            source_filters=("products/chummer/MISSING.md",),
        )


RULE_5 = """### Rule 5 — Workbench and play stay separate

`chummer6-ui` owns builder/workbench/admin/browser/desktop UX.
`chummer6-mobile` owns live-session/mobile/PWA/player/GM shell UX.
`chummer-android` owns the platform-native projection of those contract families.
It may not copy their rules, session, or replay semantics, and Play or Campaign
navigation may not hand the user to the PWA.

No silent re-merging of those surfaces is allowed.
"""
ARCHITECTURE = "# Architecture\n\n" + RULE_5 + "\n### Rule 6 — Other boundaries\n\nOther canon.\n"
STALE_ARCHITECTURE = ARCHITECTURE.replace(
    "navigation may not hand the user to the PWA.", "navigation hands the user to the PWA."
)


def ownership_tree(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> tuple[Path, Path]:
    design, target = fixture_tree(tmp_path, monkeypatch)
    (design / "products/chummer/ARCHITECTURE.md").write_text(ARCHITECTURE, encoding="utf-8")
    manifest = yaml.safe_load(publisher.MANIFEST_PATH.read_text(encoding="utf-8"))
    manifest["canonical_source_repo"] = "chummer6-design"
    manifest["product_source_groups"]["base"].append("products/chummer/ARCHITECTURE.md")
    publisher.MANIFEST_PATH.write_text(yaml.safe_dump(manifest), encoding="utf-8")
    mirror = target / ".codex-design/product/ARCHITECTURE.md"
    mirror.write_text(ARCHITECTURE, encoding="utf-8")
    return design, mirror


def tree_bytes(root: Path) -> dict[Path, bytes]:
    return {path.relative_to(root): path.read_bytes() for path in root.rglob("*") if path.is_file()}


def test_ownership_check_reports_stale_consumer_without_writing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _, mirror = ownership_tree(tmp_path, monkeypatch)
    mirror.write_text(STALE_ARCHITECTURE, encoding="utf-8")
    before = tree_bytes(tmp_path)

    assert publisher.check_ownership(repo_base=None) == 1

    output = capsys.readouterr()
    assert "[target-repo] ownership_drift: rule_5_mismatch" in output.err
    assert "checked=1 excepted=0 failures=1 mode=read-only" in output.out
    assert tree_bytes(tmp_path) == before


def test_ownership_check_preserves_platform_content_and_accepts_legacy_mirrors(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _, mirror = ownership_tree(tmp_path, monkeypatch)
    platform_text = ARCHITECTURE.replace(RULE_5, RULE_5.replace("\n", "\r\n")).replace(
        "Other canon.", "Android platform guidance deliberately differs from generic canon."
    )
    mirror.write_text(platform_text, encoding="utf-8")
    before = tree_bytes(tmp_path)

    assert publisher.check_ownership(repo_base=None, repo_filter="target-repo") == 0

    assert "ownership=ok receipt=legacy" in capsys.readouterr().out
    assert tree_bytes(tmp_path) == before


@pytest.mark.parametrize("invalid", ["### Rule 50 — Wrong rule\n\nBody.\n", RULE_5 + "\n" + RULE_5, "### Rule 5\n"])
def test_ownership_check_rejects_missing_duplicate_or_empty_rule(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, invalid: str
) -> None:
    _, mirror = ownership_tree(tmp_path, monkeypatch)
    mirror.write_text(invalid, encoding="utf-8")
    before = tree_bytes(tmp_path)

    assert publisher.check_ownership(repo_base=None, repo_filter="target-repo") == 1
    assert tree_bytes(tmp_path) == before


def test_authority_does_not_need_a_mirror_of_itself_and_must_define_rule_5(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    design, _ = ownership_tree(tmp_path, monkeypatch)
    assert publisher.check_ownership(repo_base=None) == 0

    (design / "products/chummer/ARCHITECTURE.md").write_text("no Rule 5", encoding="utf-8")
    assert publisher.check_ownership(repo_base=None, repo_filter="target-repo") == 1
    assert "canonical_ownership_invalid" in capsys.readouterr().err


def test_ownership_check_reports_explicit_exception_without_changing_content(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _, mirror = ownership_tree(tmp_path, monkeypatch)
    mirror.write_text(STALE_ARCHITECTURE, encoding="utf-8")
    manifest = yaml.safe_load(publisher.MANIFEST_PATH.read_text(encoding="utf-8"))
    manifest["ownership_check_exceptions"] = {"target-repo": "Approved platform-specific Rule 5 text"}
    publisher.MANIFEST_PATH.write_text(yaml.safe_dump(manifest), encoding="utf-8")
    before = tree_bytes(tmp_path)

    assert publisher.check_ownership(repo_base=None) == 0

    output = capsys.readouterr().out
    assert "ownership=excepted reason=Approved platform-specific Rule 5 text" in output
    assert "checked=0 excepted=1 failures=0" in output
    assert tree_bytes(tmp_path) == before


@pytest.mark.parametrize("exceptions", [[], {"target-repo": ""}, {"target-repo": True}, {"typo-repo": "approved"}])
def test_ownership_check_rejects_ambiguous_exceptions(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, exceptions: object
) -> None:
    ownership_tree(tmp_path, monkeypatch)
    manifest = yaml.safe_load(publisher.MANIFEST_PATH.read_text(encoding="utf-8"))
    manifest["ownership_check_exceptions"] = exceptions
    publisher.MANIFEST_PATH.write_text(yaml.safe_dump(manifest), encoding="utf-8")

    with pytest.raises(ValueError, match="exception"):
        publisher.check_ownership(repo_base=None)


def test_ownership_check_rejects_missing_repos_and_unconfigured_filters(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    ownership_tree(tmp_path, monkeypatch)
    monkeypatch.setattr(publisher, "_resolve_repo_root", lambda *args: (None, [tmp_path / "absent"]))
    assert publisher.check_ownership(repo_base=None, repo_filter="target-repo") == 1
    assert "ownership_missing_repo" in capsys.readouterr().err
    assert publisher.check_ownership(repo_base=None, repo_filter="typo-repo") == 2
    assert "unknown repo filter" in capsys.readouterr().err

    manifest = yaml.safe_load(publisher.MANIFEST_PATH.read_text(encoding="utf-8"))
    manifest["product_source_groups"]["base"].remove("products/chummer/ARCHITECTURE.md")
    publisher.MANIFEST_PATH.write_text(yaml.safe_dump(manifest), encoding="utf-8")
    assert publisher.check_ownership(repo_base=None, repo_filter="target-repo") == 2


def test_filtered_architecture_publication_records_verifiable_digests_only_for_named_source(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    design, mirror = ownership_tree(tmp_path, monkeypatch)
    mirror.write_text(STALE_ARCHITECTURE, encoding="utf-8")
    other_source = mirror.parent / "ONE.md"
    before = other_source.read_bytes()

    assert publisher.publish_mirrors(
        write=True, prune=False, repo_base=None, source_filters=("products/chummer/ARCHITECTURE.md",)
    ) == 0

    receipt = json.loads((mirror.parent / ".architecture-source.json").read_text(encoding="utf-8"))
    assert receipt == {
        "schema_version": 1,
        "source": "products/chummer/ARCHITECTURE.md",
        "source_sha256": hashlib.sha256((design / "products/chummer/ARCHITECTURE.md").read_bytes()).hexdigest(),
        "rule_5_sha256": hashlib.sha256(" ".join(RULE_5.split()).encode("utf-8")).hexdigest(),
    }
    assert mirror.read_text(encoding="utf-8") == ARCHITECTURE
    assert other_source.read_bytes() == before
    assert publisher.check_ownership(repo_base=None) == 0

    receipt_before = (mirror.parent / ".architecture-source.json").read_bytes()
    assert publisher.publish_mirrors(
        write=True, prune=False, repo_base=None, source_filters=("products/chummer/ONE.md",)
    ) == 0
    assert (mirror.parent / ".architecture-source.json").read_bytes() == receipt_before


def test_normal_publication_keeps_receipt_through_pruning_and_parity_check(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _, mirror = ownership_tree(tmp_path, monkeypatch)
    assert publisher.publish_mirrors(write=True, prune=True, repo_base=None) == 0
    assert (mirror.parent / ".architecture-source.json").is_file()
    before = tree_bytes(tmp_path)

    assert publisher.publish_mirrors(write=False, prune=True, repo_base=None) == 0
    assert tree_bytes(tmp_path) == before


@pytest.mark.parametrize("damage", ["stale_statement", "stale_receipt", "malformed_receipt", "wrong_source"])
def test_ownership_check_verifies_text_and_receipt_independently(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, damage: str
) -> None:
    _, mirror = ownership_tree(tmp_path, monkeypatch)
    publisher.publish_mirrors(write=True, prune=False, repo_base=None)
    receipt_path = mirror.parent / ".architecture-source.json"
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    if damage == "stale_statement":
        mirror.write_text(STALE_ARCHITECTURE, encoding="utf-8")
    elif damage == "malformed_receipt":
        receipt_path.write_text("[]", encoding="utf-8")
    else:
        receipt["rule_5_sha256" if damage == "stale_receipt" else "source"] = "wrong"
        receipt_path.write_text(json.dumps(receipt), encoding="utf-8")
    before = tree_bytes(tmp_path)

    assert publisher.check_ownership(repo_base=None, repo_filter="target-repo") == 1
    assert tree_bytes(tmp_path) == before


def test_ownership_receipt_check_does_not_expand_to_other_rules(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    design, _ = ownership_tree(tmp_path, monkeypatch)
    publisher.publish_mirrors(write=True, prune=False, repo_base=None)
    (design / "products/chummer/ARCHITECTURE.md").write_text(
        ARCHITECTURE.replace("Other canon.", "Updated Rule 6."), encoding="utf-8"
    )

    assert publisher.check_ownership(repo_base=None, repo_filter="target-repo") == 0


def test_ownership_cli_dispatches_without_publishing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    ownership_tree(tmp_path, monkeypatch)
    monkeypatch.setattr(publisher, "publish_mirrors", lambda **kwargs: pytest.fail("must not publish"))
    monkeypatch.setattr(sys, "argv", [str(MODULE_PATH), "--check-ownership", "--repo", "target-repo"])
    assert publisher.main() == 0

    monkeypatch.setattr(sys, "argv", [str(MODULE_PATH), "--check-ownership", "--source", "products/chummer/ONE.md"])
    with pytest.raises(SystemExit) as error:
        publisher.main()
    assert error.value.code == 2
