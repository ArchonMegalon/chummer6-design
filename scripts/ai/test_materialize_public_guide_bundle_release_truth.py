#!/usr/bin/env python3
from __future__ import annotations

import copy
import importlib.util
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


SCRIPT_PATH = Path(__file__).resolve().parent / "materialize_public_guide_bundle.py"
SPEC = importlib.util.spec_from_file_location("materialize_public_guide_bundle_module", SCRIPT_PATH)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

REVIEW_STATUS = "The release is under review. See the download information for separately listed previews and their limitations."
SNAPSHOT_NOTICE = "> This guide describes a reviewed snapshot. For separately listed previews and their checksums, use [official downloads](https://chummer.run/downloads). Always match the checksum to the exact build."


class ReleaseTruthWordingTests(unittest.TestCase):
    def _review_packet(self, *, artifacts: bool = True) -> dict[str, object]:
        return {
            "authority_binding_status": "bound",
            "release_posture": "review_required",
            "release_decision_status": "review_required",
            "release_status_slug": "published",
            "candidate_metadata_status": "published",
            "artifact_review_status": "under_review",
            "public_download_handoff_status": "withheld",
            "product_preview_approval_status": "not_granted",
            "available_platforms": ["Windows"] if artifacts else [],
            "missing_platforms": [],
            "shelf_truth_line": "Windows downloads are posted.",
            "architecture_scope_line": "Desktop downloads are available for Windows.",
            "authority": {
                "releaseVersion": "reviewed-candidate",
                "artifacts": [{
                    "artifactId": "reviewed-windows",
                    "platform": "windows",
                    "platformLabel": "Windows x64",
                    "head": "avalonia",
                    "kind": "installer",
                    "publicInstallRoute": "/downloads/install/reviewed-windows",
                    "fileName": "reviewed-candidate.exe",
                    "sha256": "a" * 64,
                    "sizeBytes": 42,
                    "installAccessClass": "open_public",
                    "updateFeedUrl": "https://chummer.run/updates/reviewed-candidate.json",
                }] if artifacts else [],
            },
        }

    def _generate_bundle(self, out_dir: Path, packet: dict[str, object]) -> None:
        payload = {
            "status": "published",
            "version": "reviewed-candidate",
            "publishedAt": "2026-08-02T16:05:00Z",
            "artifacts": [{"platform": "linux", "fileName": "STALE-MANIFEST.exe", "sha256": "b" * 64}],
        }
        trust = {"trust_pages": [{"id": "help", "sections": [{
            "id": "install-update", "body": "STALE install advice", "bullets": ["Install it now."],
        }]}]}
        MODULE._generate_download(out_dir, {}, payload, packet, "test authority", {})
        MODULE._generate_status(out_dir, trust, {}, payload, packet)
        MODULE._generate_now_pages(out_dir, {}, payload, packet)
        MODULE._generate_help(out_dir, "", trust, payload, packet)
        MODULE._generate_from_chummer5a_to_chummer6(out_dir, {}, {}, payload, packet)
        (out_dir / "README.md").write_text(self._render_root(packet), encoding="utf-8")

    def _render_root(self, packet: dict[str, object]) -> str:
        with tempfile.TemporaryDirectory() as temp_dir:
            out_dir = Path(temp_dir)
            with patch.object(MODULE, "_load_registry_status", return_value="complete"), patch.object(
                MODULE, "_image_rows", return_value=[]
            ):
                MODULE._generate_root(
                    out_dir,
                    manifest={},
                    page_registry={
                        "page_types": {
                            "root_story_github_readme": {
                                "primary_cta_order": ["download", "participate", "download"],
                            },
                        },
                    },
                    part_registry={"parts": []},
                    landing_manifest={},
                    trust_payload={},
                    progress={"phase_label": "Old preview status"},
                    release_payload={
                        "status": "published",
                        "artifacts": [{"platform": "windows"}, {"platform": "linux"}],
                    },
                    release_truth_packet=packet,
                    primary_route_registry={"jobs": []},
                    flagship_parity_registry={"families": []},
                )
            return (out_dir / "README.md").read_text(encoding="utf-8")

    def _assert_root_entry_contract(self, readme: str, expected_status: str) -> None:
        current_section = readme.split("## What is real now\n\n", 1)[1].split("## Start here", 1)[0]
        self.assertEqual(
            current_section,
            f"{expected_status}\n\n"
            "- Help, contact, privacy, and terms pages are live.\n"
            "- More campaign-ledger depth and steadier desktop polish are still coming.\n\n",
        )
        self.assertEqual(readme.count(expected_status), 1)
        self.assertEqual(readme.count("](DOWNLOAD.md)"), 1)
        self.assertIn("[Download information](DOWNLOAD.md)", readme)
        self.assertEqual(readme.count("](FROM_CHUMMER5A_TO_CHUMMER6.md)"), 1)
        self.assertIn("[From Chummer5a to Chummer6](FROM_CHUMMER5A_TO_CHUMMER6.md)", readme)
        self.assertIn(
            "[Report a desktop bug](https://github.com/ArchonMegalon/chummer6-ui/issues)", readme
        )
        self.assertIn("Keep [private details](feedback/README.md) out of reports.", readme)
        self.assertNotIn("https://github.com/ArchonMegalon/Chummer6/issues", readme)
        self.assertEqual(readme.count("https://chummer.run/downloads"), 0)
        self.assertNotIn("Old preview status", readme)
        self.assertNotIn("Detailed release record", readme)
        visible_copy = re.sub(r"\]\([^)]*\)", "]", readme)
        self.assertNotRegex(visible_copy, r"[:;]")

    def test_generate_root_distinguishes_bound_review_from_unbound_authority(self) -> None:
        for binding, posture, decision in (
            ("bound", "review_required", "review_required"),
            ("bound", "preview_ready", "review_required"),
            ("bound", "review_required", "preview_ready"),
            ("bound", "stable_ready", "review_required"),
            ("unbound_review_placeholder", "preview_ready", "preview_ready"),
        ):
            with self.subTest(binding=binding, posture=posture, decision=decision):
                readme = self._render_root({
                    "authority_binding_status": binding,
                    "authority": {"artifacts": [{"platform": "macos"}]},
                    "release_posture": posture,
                    "release_decision_status": decision,
                    "release_status_slug": "published",
                    "readme_status_line": "macOS downloads are posted.",
                    "shelf_truth_line": "macOS downloads are posted.",
                    "review_required_banner": "Detailed release record",
                    "short_release_summary": "Detailed release record",
                    "desktop_pick_line": "Detailed release record",
                    "quality_gap_line": "Detailed release record",
                    "architecture_scope_line": "Detailed release record",
                })
                self._assert_root_entry_contract(
                    readme, REVIEW_STATUS if binding == "bound" else "Public downloads are on hold while release review is open."
                )
                self.assertNotIn("downloads are posted", readme)

    def test_review_pages_scope_candidates_and_keep_authority_and_hashes_unchanged(self) -> None:
        for artifacts in (True, False):
            for binding in ("bound", "unbound_review_placeholder"):
                with self.subTest(artifacts=artifacts, binding=binding), tempfile.TemporaryDirectory() as temp_dir:
                    out_dir = Path(temp_dir)
                    packet = self._review_packet(artifacts=artifacts)
                    packet["authority_binding_status"] = binding
                    original = copy.deepcopy(packet)
                    self._generate_bundle(out_dir, packet)
                    self.assertEqual(packet, original)
                    for name in (
                        "DOWNLOAD.md", "STATUS.md", "NOW/current-status.md", "HELP.md", "FROM_CHUMMER5A_TO_CHUMMER6.md",
                    ):
                        body = (out_dir / name).read_text(encoding="utf-8")
                        self.assertEqual(body.splitlines().count(SNAPSHOT_NOTICE), 1, name)
                        self.assertLess(body.index(SNAPSHOT_NOTICE), body.index("\n## "), name)
                        self.assertNotRegex(body, r"(?i)\btoday\b", name)
                        self.assertNotIn("https://chummer.run/downloads/install/", body, name)
                        self.assertNotIn("updates/reviewed-candidate.json", body, name)
                        self.assertNotIn("STALE", body, name)
                        self.assertNotIn("Public downloads are already visible", body, name)
                    for name in ("DOWNLOAD.md", "STATUS.md", "NOW/current-status.md"):
                        body = (out_dir / name).read_text(encoding="utf-8")
                        for line in (
                            "- Candidate metadata: Published.",
                            "- Artifact review: Under review.",
                            "- Public download handoff: Withheld.",
                            "- Product preview approval: Not granted.",
                        ):
                            self.assertEqual(body.splitlines().count(line), 1, name)
                    download = (out_dir / "DOWNLOAD.md").read_text(encoding="utf-8")
                    self.assertEqual(download.count(f"`{'a' * 64}`"), int(artifacts and binding == "bound"))
                    self.assertNotIn("b" * 64, download)
                    MODULE._assert_public_bundle_language(out_dir, packet)

    def test_approved_states_keep_existing_handoffs_without_snapshot_notice(self) -> None:
        for decision in ("preview_ready", "stable_ready"):
            with self.subTest(decision=decision), tempfile.TemporaryDirectory() as temp_dir:
                out_dir = Path(temp_dir)
                packet = self._review_packet()
                packet.update({
                    "release_posture": decision, "release_decision_status": decision,
                    "artifact_review_status": "passed", "public_download_handoff_status": "enabled",
                    "product_preview_approval_status": "granted",
                })
                self._generate_bundle(out_dir, packet)
                for path in out_dir.rglob("*.md"):
                    self.assertNotIn(SNAPSHOT_NOTICE, path.read_text(encoding="utf-8"))
                download = (out_dir / "DOWNLOAD.md").read_text(encoding="utf-8")
                self.assertIn("[Open download](https://chummer.run/downloads/install/reviewed-windows)", download)
                self.assertIn("Public download handoff: Enabled.", download)
                self.assertIn("https://chummer.run/updates/reviewed-candidate.json", download)
                MODULE._assert_public_bundle_language(out_dir, packet)

    def test_review_decision_overrides_stable_posture_without_changing_authority(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            out_dir = Path(temp_dir)
            packet = self._review_packet()
            packet["release_posture"] = "stable_ready"
            original = copy.deepcopy(packet)
            self._generate_bundle(out_dir, packet)
            self.assertEqual(packet, original)
            self.assertFalse(MODULE._release_posture_is_gold_supported(packet))
            self.assertNotIn("gold-supported", (out_dir / "DOWNLOAD.md").read_text(encoding="utf-8"))
            MODULE._assert_public_bundle_language(out_dir, packet)

    def test_published_handoff_facets_do_not_promote_a_review_required_snapshot(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            out_dir = Path(temp_dir)
            packet = self._review_packet()
            packet.update({
                "artifact_review_status": "passed", "public_download_handoff_status": "enabled",
                "product_preview_approval_status": "granted",
            })
            original = copy.deepcopy(packet)
            self._generate_bundle(out_dir, packet)
            self.assertEqual(packet, original)
            self._assert_root_entry_contract((out_dir / "README.md").read_text(encoding="utf-8"), REVIEW_STATUS)
            for name in ("DOWNLOAD.md", "STATUS.md", "NOW/current-status.md"):
                body = (out_dir / name).read_text(encoding="utf-8")
                self.assertIn("Artifact review: Passed.", body)
                self.assertIn("Public download handoff: Enabled.", body)
                self.assertIn("Product preview approval: Granted.", body)
                self.assertNotIn("https://chummer.run/downloads/install/", body)
                self.assertNotIn("downloads are posted.", body)
            MODULE._assert_public_bundle_language(out_dir, packet)

    def test_review_language_rejects_missing_late_or_repeated_notices_and_status(self) -> None:
        for name in ("DOWNLOAD.md", "STATUS.md", "NOW/current-status.md", "HELP.md", "FROM_CHUMMER5A_TO_CHUMMER6.md", "README.md"):
            expected = REVIEW_STATUS if name == "README.md" else SNAPSHOT_NOTICE
            alterations = ("missing", "repeated", "repeated_inline") if name == "README.md" else ("missing", "late", "repeated", "repeated_inline")
            for alteration in alterations:
                with self.subTest(name=name, alteration=alteration), tempfile.TemporaryDirectory() as temp_dir:
                    out_dir = Path(temp_dir)
                    packet = self._review_packet()
                    self._generate_bundle(out_dir, packet)
                    path = out_dir / name
                    body = path.read_text(encoding="utf-8")
                    if alteration in {"missing", "late"}:
                        body = body.replace(expected + "\n", "")
                    if alteration in {"repeated", "late"}:
                        body += "\n" + expected + "\n"
                    if alteration == "repeated_inline":
                        body += "\n- " + expected + "\n"
                    path.write_text(body, encoding="utf-8")
                    with self.assertRaisesRegex(SystemExit, "public_bundle_language_failed"):
                        MODULE._assert_public_bundle_language(out_dir, packet)

    def test_review_language_rejects_stale_claims_and_direct_handoffs(self) -> None:
        for claim in (
            "No public downloads are posted right now.",
            "Public downloads are on hold while release review is open.",
            "There is no public Linux download today.",
            "Windows downloads are posted.",
            "Access: Public download.",
            "Download: [Open download](https://chummer.run/downloads/install/candidate)",
            "[Installer](https://chummer.run/downloads/install/candidate)",
            "[File](/downloads/g/candidate/files/setup.exe)",
            "[Installer](https://example.test/setup.exe)",
        ):
            with self.subTest(claim=claim), tempfile.TemporaryDirectory() as temp_dir:
                out_dir = Path(temp_dir)
                packet = self._review_packet()
                self._generate_bundle(out_dir, packet)
                with (out_dir / "DOWNLOAD.md").open("a", encoding="utf-8") as handle:
                    handle.write("\n" + claim + "\n")
                with self.assertRaisesRegex(SystemExit, "public_bundle_language_failed"):
                    MODULE._assert_public_bundle_language(out_dir, packet)

    def test_generate_root_rejects_bound_packet_without_known_release_decision(self) -> None:
        for decision in ("", "unknown"):
            with self.subTest(decision=decision), self.assertRaisesRegex(
                ValueError, "README release status requires a known release decision"
            ):
                self._render_root({
                    "authority_binding_status": "bound",
                    "authority": {"artifacts": [{"platform": "macos"}]},
                    "release_decision_status": decision,
                    "shelf_truth_line": "macOS downloads are posted.",
                })

    def test_generate_root_projects_one_current_status_from_approved_authority(self) -> None:
        for posture, status, artifacts, shelf_line, expected in (
            (
                "stable_ready", "published", [{"platform": "macos"}],
                "macOS downloads are posted.", "macOS downloads are posted.",
            ),
            (
                "preview_ready", "unpublished", [{"platform": "macos"}], "",
                "Preview downloads are visible for macOS, but the main release is not published yet.",
            ),
            (
                "preview_ready", "published", [], "",
                "The release is published, but no downloadable files are posted right now.",
            ),
            (
                "preview_ready", "unpublished", [], "No public downloads are posted right now.",
                "No public downloads are posted right now.",
            ),
        ):
            with self.subTest(posture=posture, status=status, artifacts=artifacts):
                readme = self._render_root({
                    "authority_binding_status": "bound",
                    "authority": {"artifacts": artifacts},
                    "release_posture": posture,
                    "release_decision_status": posture,
                    "release_status_slug": status,
                    "shelf_truth_line": shelf_line,
                    "review_required_banner": "Detailed release record",
                    "short_release_summary": "Detailed release record",
                    "desktop_pick_line": "Detailed release record",
                    "quality_gap_line": "Detailed release record",
                    "architecture_scope_line": "Detailed release record",
                })
                self._assert_root_entry_contract(readme, expected)
                self.assertNotIn("Windows and Linux downloads", readme)
                self.assertNotIn("Public downloads are on hold", readme)

    def test_public_shelf_truth_line_uses_minimal_posted_download_language(self) -> None:
        artifacts = [
            {"platform": "windows", "platformLabel": "Windows x64"},
            {"platform": "linux", "platformLabel": "Linux x64"},
        ]
        self.assertEqual(
            MODULE._public_shelf_truth_line("published", artifacts),
            "Windows and Linux downloads are posted.",
        )

    def test_public_shelf_truth_line_marks_unpublished_downloads_as_preview(self) -> None:
        self.assertEqual(
            MODULE._public_shelf_truth_line(
                "unpublished",
                [
                    {"platform": "windows", "platformLabel": "Windows x64"},
                    {"platform": "linux", "platformLabel": "Linux x64"},
                ],
            ),
            "Preview downloads are visible for Windows and Linux, but the main release is not published yet.",
        )

    def test_public_architecture_scope_line_names_missing_architectures(self) -> None:
        self.assertEqual(
            MODULE._public_architecture_scope_line(
                [
                    {"platform": "windows", "platformLabel": "Windows x64"},
                    {"platform": "linux", "platformLabel": "Linux x64"},
                ]
            ),
            "Desktop downloads are available for Linux x64 and Windows x64 only. No download is posted for Windows ARM64, Linux ARM64, and macOS x64 yet.",
        )

    def test_release_truth_missing_platform_labels_normalizes_singular_packet_value(self) -> None:
        self.assertEqual(
            MODULE._release_truth_missing_platform_labels({"missing_platforms": ["osx"]}, []),
            ["macOS"],
        )

    def test_release_truth_missing_platform_labels_normalizes_and_deduplicates_packet_values(self) -> None:
        self.assertEqual(
            MODULE._release_truth_missing_platform_labels(
                {"missing_platforms": ["linux", "macos", "osx"]},
                [],
            ),
            ["Linux", "macOS"],
        )

    def test_public_known_issue_summary_removes_internal_gold_ready_shelf_noise(self) -> None:
        self.assertEqual(
            MODULE._public_known_issue_summary(
                {
                    "knownIssueSummary": "Release status is missing or stale on this shelf, so preview publication is visible but not yet gold-ready.",
                    "status": "published",
                }
            ),
            "Release status details are being refreshed for the current downloads.",
        )

    def test_load_chummer6_public_release_truth_packet_reads_owned_packet(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            source_root = Path(temp_dir)
            packet_path = source_root / ".guide-internal" / "receipts" / "CHUMMER6_PUBLIC_RELEASE_TRUTH_PACKET.generated.json"
            packet_path.parent.mkdir(parents=True)
            packet_path.write_text(
                json.dumps({"status": "pass", "missing_platforms": ["macOS"]}),
                encoding="utf-8",
            )
            original_env = MODULE.os.environ.get(MODULE.CHUMMER6_PUBLIC_GUIDE_SOURCE_ROOT_ENV)
            try:
                MODULE.os.environ[MODULE.CHUMMER6_PUBLIC_GUIDE_SOURCE_ROOT_ENV] = str(source_root)
                packet = MODULE._load_chummer6_public_release_truth_packet(source_root)
            finally:
                if original_env is None:
                    MODULE.os.environ.pop(MODULE.CHUMMER6_PUBLIC_GUIDE_SOURCE_ROOT_ENV, None)
                else:
                    MODULE.os.environ[MODULE.CHUMMER6_PUBLIC_GUIDE_SOURCE_ROOT_ENV] = original_env

        self.assertEqual(packet, {"status": "pass", "missing_platforms": ["macOS"]})

    def test_missing_required_platform_labels_stays_empty_for_explicit_mac_only_preview_contract(self) -> None:
        artifacts = [
            {
                "platform": "macos",
                "arch": "arm64",
                "platformId": "osx-arm64",
                "platformLabel": "macOS ARM64",
            }
        ]
        self.assertEqual(MODULE._release_truth_missing_platform_labels({"missing_platforms": []}, artifacts), [])

    def test_load_release_channel_prefers_explicit_portal_override(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            stale_registry_root = root / "registry"
            stale_registry_root.joinpath(".codex-studio", "published").mkdir(parents=True, exist_ok=True)
            stale_manifest = stale_registry_root / ".codex-studio" / "published" / "RELEASE_CHANNEL.generated.json"
            stale_manifest.write_text(
                json.dumps(
                    {
                        "status": "published",
                        "publishedAt": "2026-05-25T07:28:45Z",
                        "channelId": "public_stable",
                    }
                ),
                encoding="utf-8",
            )

            live_manifest = root / "portal-release-channel.json"
            live_manifest.write_text(
                json.dumps(
                    {
                        "status": "published",
                        "publishedAt": "2026-05-25T21:04:33Z",
                        "channelId": "preview",
                    }
                ),
                encoding="utf-8",
            )

            original_root_env = MODULE.os.environ.get(MODULE.HUB_REGISTRY_ROOT_ENV)
            original_paths_env = MODULE.os.environ.get(MODULE.PORTAL_RELEASE_CHANNEL_PATHS_ENV)
            try:
                MODULE.os.environ[MODULE.PORTAL_RELEASE_CHANNEL_PATHS_ENV] = str(live_manifest)
                MODULE.os.environ[MODULE.HUB_REGISTRY_ROOT_ENV] = str(stale_registry_root)
                payload, label = MODULE._load_release_channel(root)
            finally:
                if original_root_env is None:
                    MODULE.os.environ.pop(MODULE.HUB_REGISTRY_ROOT_ENV, None)
                else:
                    MODULE.os.environ[MODULE.HUB_REGISTRY_ROOT_ENV] = original_root_env
                if original_paths_env is None:
                    MODULE.os.environ.pop(MODULE.PORTAL_RELEASE_CHANNEL_PATHS_ENV, None)
                else:
                    MODULE.os.environ[MODULE.PORTAL_RELEASE_CHANNEL_PATHS_ENV] = original_paths_env

        self.assertEqual(payload.get("channelId"), "preview")
        self.assertEqual(label, live_manifest.as_posix())

    def test_load_release_channel_reads_env_paths(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            env_manifest = root / "env-portal-channel.json"
            env_manifest.write_text(
                json.dumps(
                    {
                        "status": "published",
                        "publishedAt": "2026-06-30T10:00:00Z",
                        "channelId": "env-preview",
                    }
                ),
                encoding="utf-8",
            )

            original_env = MODULE.os.environ.get(MODULE.PORTAL_RELEASE_CHANNEL_PATHS_ENV)
            try:
                MODULE.os.environ[MODULE.PORTAL_RELEASE_CHANNEL_PATHS_ENV] = str(env_manifest)
                payload, label = MODULE._load_release_channel(root)
            finally:
                if original_env is None:
                    MODULE.os.environ.pop(MODULE.PORTAL_RELEASE_CHANNEL_PATHS_ENV, None)
                else:
                    MODULE.os.environ[MODULE.PORTAL_RELEASE_CHANNEL_PATHS_ENV] = original_env

        self.assertEqual(payload.get("channelId"), "env-preview")
        self.assertEqual(label, env_manifest.as_posix())

    def test_generate_status_uses_missing_installer_lane_line_from_release_truth_packet(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            out_dir = Path(temp_dir)
            MODULE._generate_status(
                out_dir,
                trust_payload={},
                progress={"phase_label": "Usable preview"},
                release_payload={
                    "status": "published",
                    "publishedAt": "2026-07-04T17:48:20Z",
                    "artifacts": [
                        {"platform": "windows", "arch": "x64", "platformLabel": "Windows x64"},
                        {"platform": "linux", "arch": "x64", "platformLabel": "Linux x64"},
                    ],
                },
                release_truth_packet={
                    "published_line": "Published: July 4, 2026 at 17:48 UTC.",
                    "release_status": "Published",
                    "shelf_truth_line": "Windows and Linux downloads are posted.",
                    "architecture_scope_line": "Desktop downloads are available for Linux x64 and Windows x64 only. No public download is posted for Linux ARM64, Windows ARM64, and macOS yet.",
                    "missing_platforms": ["macOS"],
                    "missing_installer_lane_line": "macOS does not have a normal installer yet.",
                },
            )

            status = (out_dir / "STATUS.md").read_text(encoding="utf-8")

        self.assertIn("macOS does not have a normal installer yet.", status)
        self.assertNotIn("Still missing from the public download page", status)

    def test_generate_download_withholds_bound_artifacts_while_review_is_required(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            out_dir = Path(temp_dir)
            MODULE._generate_download(
                out_dir,
                progress={"phase_label": "Release review required"},
                release_payload={"status": "review_required"},
                release_truth_packet={
                    "authority_binding_status": "bound",
                    "release_status_slug": "published",
                    "release_status": "Published",
                    "release_posture": "review_required",
                    "release_decision_status": "review_required",
                    "available_platforms": ["windows"],
                    "authority": {
                        "releaseVersion": "run-20260802-160500",
                        "artifacts": [
                            {
                                "artifactId": "avalonia-win-x64-installer",
                                "platform": "windows",
                                "platformLabel": "Windows x64",
                                "head": "avalonia",
                                "kind": "installer",
                                "publicInstallRoute": "/downloads/install/avalonia-win-x64-installer",
                                "sha256": "a" * 64,
                                "sizeBytes": 42,
                                "installAccessClass": "open_public",
                            }
                        ],
                    },
                },
                release_source="test authority",
                release_experience={},
            )

            download = (out_dir / "DOWNLOAD.md").read_text(encoding="utf-8")

        self.assertIn("## Reviewed candidate snapshot", download)
        self.assertIn("Windows artifact metadata is listed for review", download)
        self.assertIn("Access: Listed for review; download handoff withheld.", download)
        self.assertIn("Withheld route `/downloads/install/avalonia-win-x64-installer`", download)
        self.assertNotIn(
            "https://chummer.run/downloads/install/avalonia-win-x64-installer",
            download,
        )
        self.assertNotIn("Access: Public download.", download)
        self.assertNotIn("Download: [Open download]", download)
        self.assertNotIn("Where an installer exists, start there.", download)

    def test_review_language_preserves_unbound_readme_state(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            out_dir = Path(temp_dir)
            (out_dir / "README.md").write_text(
                "# Chummer6\n\nPublic downloads are on hold while release review is open.\n",
                encoding="utf-8",
            )

            MODULE._assert_public_bundle_language(
                out_dir,
                {
                    "release_posture": "review_required",
                    "release_decision_status": "review_required",
                },
            )

if __name__ == "__main__":
    unittest.main()
