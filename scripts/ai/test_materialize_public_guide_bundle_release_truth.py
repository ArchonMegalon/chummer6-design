#!/usr/bin/env python3
from __future__ import annotations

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


class ReleaseTruthWordingTests(unittest.TestCase):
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
        self.assertNotIn("https://chummer.run/downloads", readme)
        self.assertNotIn("Old preview status", readme)
        self.assertNotIn("Detailed release record", readme)
        visible_copy = re.sub(r"\]\([^)]*\)", "]", readme)
        self.assertNotRegex(visible_copy, r"[:;]")

    def test_generate_root_withholds_downloads_until_authority_approves_them(self) -> None:
        for binding, posture, decision in (
            ("bound", "review_required", "review_required"),
            ("bound", "preview_ready", "review_required"),
            ("bound", "review_required", "preview_ready"),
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
                    readme, "Public downloads are on hold while release review is open."
                )
                self.assertNotIn("downloads are posted", readme)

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

        self.assertIn("## Release review", download)
        self.assertIn("Windows artifact metadata is listed for review", download)
        self.assertIn("Access: Listed for review; download handoff withheld.", download)
        self.assertIn("Review route (currently withheld)", download)
        self.assertIn(
            "https://chummer.run/downloads/install/avalonia-win-x64-installer",
            download,
        )
        self.assertNotIn("Access: Public download.", download)
        self.assertNotIn("Download: [Open download]", download)
        self.assertNotIn("Where an installer exists, start there.", download)

    def test_review_language_allows_an_explicit_no_downloads_statement(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            out_dir = Path(temp_dir)
            (out_dir / "DOWNLOAD.md").write_text(
                "# Download\n\nNo public downloads are posted right now.\n",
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
