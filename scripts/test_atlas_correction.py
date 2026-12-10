"""Regression checks for the automated private Atlas correction boundary."""
import importlib.util
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("atlas_correction", Path(__file__).with_name("atlas-correction.py"))
atlas = importlib.util.module_from_spec(spec)
spec.loader.exec_module(atlas)

BASE = "a" * 40
HEAD = "b" * 40
BOT = "atlas-corrections[bot]"
ARTICLE = "src/content/docs/upi/payment-status-reconciliation.md"
EVIDENCE = "research/evidence/UPI-005.md"
ATTESTATION = "research/attestations/UPI-005.md"
SOURCE = "https://www.rbi.org.in/notification"


def sample_patch():
    return {
        "old": "Use the old confirmation wording.",
        "new": "Use the verified confirmation wording.",
        "claim_id": "UPI-005-C1",
        "claim": "The confirmation wording applies to this record.",
        "source": SOURCE,
        "locator": "Clause 2",
        "quote": "Experimental fixture with a long enough quote.",
    }


class CorrectionTests(unittest.TestCase):
    def test_private_input_is_encrypted_and_only_existing_public_text_becomes_context(self):
        envelope = "atlas-report-v1:" + "b" * 16 + ":" + "c" * 90
        payload = {
            "recordId": "UPI-005",
            "pagePath": "/india-fintech-risk-atlas/upi/payment-status-reconciliation/",
            "pageTitle": "Private name",
            "section": "Common patterns",
            "reason": "Unclear / typo",
            "quote": "Use the old confirmation wording.",
            "note": "Private name at reader@example.invalid. Please correct confirmation wording.",
            "sourceUrl": "https://example.invalid/private",
        }
        published = "---\nrecordId: UPI-005\n---\n## Common patterns\n\nUse the old confirmation wording.\n\n## References\n"
        with patch.object(atlas.subprocess, "run", return_value=atlas.subprocess.CompletedProcess([], 0, atlas.compact(payload))):
            record, file, report = atlas.parse_report({"body": envelope})
        self.assertEqual((record, file), ("UPI-005", ARTICLE))
        context = atlas.public_report_context(report, published, "")
        self.assertEqual(context, {"reason": "Unclear / typo", "published_passage": payload["quote"], "already_cited_source": ""})
        with self.assertRaises(atlas.Held):
            atlas.parse_report({"body": payload["note"]})
        with self.assertRaises(atlas.Held):
            atlas.public_report_context(payload | {"quote": "Private name", "note": "Unrelated note"}, published, "")

    def test_only_approved_https_source_hosts_are_allowed(self):
        self.assertTrue(atlas.safe_source(SOURCE))
        self.assertFalse(atlas.safe_source("https://rbi.org.in.evil.test/a"))
        self.assertFalse(atlas.safe_source("https://rbi.org.in@evil.test/a"))
        self.assertFalse(atlas.safe_source("https://rbi.org.in:443/a"))
        self.assertFalse(atlas.safe_source("http://rbi.org.in/a"))
        self.assertFalse(atlas.safe_source("https://127.0.0.1/a"))

    def test_refuses_arbitrary_markdown_and_nonfree_model(self):
        mod = sample_patch() | {"new": '<script>alert("hi")</script>'}
        with self.assertRaises(atlas.Held):
            atlas.cleaned_patch(mod)
        with self.assertRaises(atlas.Held):
            atlas.model_result("openai/a-paid-model", "", {}, {})

    def test_exact_bot_receipt_and_paths(self):
        def changed(*args):
            return "\n".join((ARTICLE, EVIDENCE, ATTESTATION)) if "--diff-filter=ADR" not in args else ""

        receipt = atlas.receipt_text(BASE, HEAD, "UPI-005")
        comment = {"user": {"login": BOT, "type": "Bot"}, "body": receipt}
        with patch.object(atlas, "run", side_effect=changed), patch.object(atlas, "github", return_value=[comment]), \
             patch.object(atlas, "record_paths", return_value=(ARTICLE, EVIDENCE, ATTESTATION)):
            self.assertTrue(atlas.automate_scope(BASE, HEAD, "10", BOT, BOT))
            self.assertFalse(atlas.automate_scope(BASE, "c" * 40, "10", BOT, BOT))
            self.assertFalse(atlas.automate_scope(BASE, HEAD, "10", BOT, "someone"))
            comment["user"] = {"login": BOT, "type": "User"}
            self.assertFalse(atlas.automate_scope(BASE, HEAD, "10", BOT, BOT))
        self.assertFalse(atlas.scoped_paths("UPI-005", ARTICLE, [ARTICLE, EVIDENCE, "scripts/check-attestations.py"]))
        self.assertFalse(atlas.scoped_paths("UPI-005", ARTICLE, [ARTICLE, EVIDENCE, "research/evidence/UPI-006.md"]))
        self.assertTrue(atlas.scoped_paths("UPI-005", ARTICLE, [ARTICLE, EVIDENCE, *atlas.EXPORTS]))

    def test_publisher_rejects_post_review_changes(self):
        proposal = {"base": BASE, "record": "UPI-005", "article": ARTICLE, "patch": sample_patch()}
        paths = (ARTICLE, EVIDENCE, ATTESTATION)
        contents = ("reviewed article", "reviewed evidence", "reviewed attestation")
        with tempfile.TemporaryDirectory() as folder:
            draft_path = Path(folder) / "proposal.json"
            receipt = Path(folder) / "receipt.json"
            atlas.dump(draft_path, proposal)
            atlas.dump(receipt, {"base": BASE, "proposal": atlas.digest(proposal), "files": atlas.digest(dict(zip(paths, contents)))})
            read = atlas.read

            def read_checked(file):
                return dict(zip(paths, contents))[file] if file in paths else read(file)

            def git(*args):
                if args[1] == "rev-parse":
                    return BASE
                if args[1] == "diff":
                    return "\n".join(paths)
                return ""

            with patch.object(atlas, "record_paths", return_value=paths), patch.object(atlas, "read", side_effect=read_checked), \
                 patch.object(atlas, "run", side_effect=git), patch("builtins.print"):
                atlas.publish_check(draft_path, receipt)
                contents = ("different article", "reviewed evidence", "reviewed attestation")
                with self.assertRaises(atlas.Held):
                    atlas.publish_check(draft_path, receipt)

    def test_two_pass_flow_reopens_source_and_applies_exact_verified_files(self):
        issue = {
            "title": "[Flag] UPI-005: Whole page",
            "body": (
                "- **Record:** \x60UPI-005\x60\n"
                "- **Page:** \x60/upi/payment-status-reconciliation/\x60\n"
                "### Quoted text\n\x60\x60\x60text\nUse the old confirmation wording.\n\x60\x60\x60\n"
                "### Reader note\n\x60\x60\x60text\nPlease correct confirmation wording.\n\x60\x60\x60\n"
            ),
        }
        draft = sample_patch()
        with tempfile.TemporaryDirectory() as folder:
            saved_cwd = Path.cwd()
            os.chdir(folder)
            try:
                for item in (ARTICLE, EVIDENCE, ATTESTATION):
                    Path(item).parent.mkdir(parents=True, exist_ok=True)
                atlas.write(ARTICLE, "---\nrecordId: UPI-005\nreviewStage: source-checked\n---\n\n"
                            "Use the old confirmation wording.\n\n## References\n")
                atlas.write(EVIDENCE, f"| \x60UPI-005-C1\x60 | Official | Previous claim. | [Primary source]({SOURCE}) | Clause 1 | Existing scope | supported |\n")
                atlas.write(ATTESTATION, "Independent reviewer: PENDING\n")
                reader = {
                    "section": "Whole page", "reason": "Unclear / typo",
                    "quote": "Use the old confirmation wording.",
                    "note": "Fixture person reader@example.invalid says words need checking.",
                    "sourceUrl": "",
                }
                with patch.object(atlas, "private_issue", return_value=issue), \
                     patch.object(atlas, "parse_report", return_value=("UPI-005", ARTICLE, reader)), \
                     patch.object(atlas, "run", return_value=BASE), \
                     patch.object(atlas, "fetch_source", return_value=draft["quote"]) as source, \
                     patch.object(atlas, "model_result", side_effect=[draft, {"verified": True, "quote": draft["quote"]}]) as model:
                    atlas.draft_report("42", "proposal.json")
                    atlas.review_report("proposal.json", "review.json")
                    atlas.apply_review("proposal.json", "review.json")
                self.assertEqual([call.args[0] for call in source.call_args_list], [SOURCE, SOURCE])
                self.assertNotEqual(model.call_args_list[0].args[0], model.call_args_list[1].args[0])
                self.assertNotIn("reader@example.invalid", atlas.compact(model.call_args_list[0].args[2]))
                self.assertNotIn("report_context", model.call_args_list[1].args[2])
                self.assertIn(draft["new"], atlas.read(ARTICLE))
                self.assertIn(draft["claim"], atlas.read(EVIDENCE))
                self.assertIn("Independent reviewer: PENDING", atlas.read(ATTESTATION))
            finally:
                os.chdir(saved_cwd)

    def test_draft_cannot_use_the_reviewer_model(self):
        model = "google/gemma-4-31b-it:free"
        with patch.dict(os.environ, {"ATLAS_DRAFT_MODEL": model, "ATLAS_REVIEW_MODEL": model}):
            with self.assertRaises(atlas.Held):
                atlas.draft_report("42", "unused")


if __name__ == "__main__":
    unittest.main()
