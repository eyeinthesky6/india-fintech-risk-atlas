"""Regression tests for the UPI public-only publishing boundary."""
import importlib.util
from io import BytesIO
import json
from pathlib import Path
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("upi_research", Path(__file__).with_name("atlas-upi-research.py"))
research = importlib.util.module_from_spec(spec)
spec.loader.exec_module(research)

RBI = "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12345&Mode=0"
NPCI = "https://www.npci.org.in/uploads/UPI_Circular_123.pdf"
BASE, HEAD = "a" * 40, "b" * 40
BOT = "atlas-correction-publisher[bot]"


class ResearchBoundaryTest(unittest.TestCase):
    def test_restrict_and_deduplicate_publication_addresses(self):
        self.assertEqual(research.publication_identity(RBI),
                         research.publication_identity("https://rbi.org.in/scripts/notificationuser.aspx?id=12345"))
        self.assertTrue(research.publication_identity(NPCI).startswith("NPCI:"))
        for invalid in (RBI + "&customer=42", RBI + "#private", "https://www.cashfree.com/article",
                        "https://rbi.org.in.bad.test/scripts/NotificationUser.aspx?Id=12345",
                        "https://localhost/private", "https://subdomain.rbi.org.in/scripts/NotificationUser.aspx?Id=3"):
            self.assertIsNone(research.publication_identity(invalid))

    def test_npci_circular_receipt_and_deduplication(self):
        page = "NPCI/UPI/OC No.241/2026 \u2013 27\nSubject: Revision of dispute routing logic for UPI P2M transactions"
        number, subject = research.npci_header(page)
        self.assertEqual(number, "NPCI/UPI/OC 241/2026-27")
        self.assertIn("UPI P2M", subject)
        self.assertTrue(research.circular_is_registered(number, (page, "")))
        self.assertIsNone(research.publication_identity("https://www.npci.org.in/uploads/%2e%2e%2fprivate.pdf"))
        self.assertIsNone(research.publication_identity("https://www.npci.org.in/circulars/upi"))
        self.assertEqual(research.canonical_npci_pdf(NPCI + "?frmapp=yes#page=1"), NPCI)
        self.assertIsNone(research.canonical_npci_pdf(NPCI + "?redirect=other"))

    def test_known_npci_ocr_confusion_does_not_reach_the_public_heading(self):
        self.assertEqual(research.normalize_npci_ocr("UP! acceptance for small merchants"),
                         "UPI acceptance for small merchants")
        self.assertEqual(research.normalize_npci_ocr("GROUP!"), "GROUP!")

    def test_snapshot_requires_exact_bytes(self):
        from tempfile import TemporaryDirectory
        import hashlib

        raw = b"%PDF-test fixture"
        with TemporaryDirectory() as directory:
            path = Path(directory) / "proposal.json"
            artifact = path.with_name(research.SOURCE_PDF)
            artifact.write_bytes(raw)
            proposal = {"snapshot": {"sha256": hashlib.sha256(raw).hexdigest(), "circular": "NPCI/UPI/OC 241/2026-27"}}
            self.assertEqual(research.verify_snapshot(path, proposal), raw)
            artifact.write_bytes(raw + b"modified")
            with self.assertRaises(research.core.Held):
                research.verify_snapshot(path, proposal)

    def test_unspecified_record_rotates_across_real_upi_ids(self):
        candidate = next(research.revision_candidates())
        self.assertRegex(candidate[0], r"^UPI-\d{3}$")
        self.assertIn(candidate[0], research.core.read(candidate[1][0]))

    def test_reject_reader_text_and_unsafe_markdown(self):
        for value in ("someone@example.com", "+91 9876543210", "[label](https://example.com)", "first\nsecond"):
            self.assertFalse(research.plain(value, 300))

    def test_verified_receipt_allows_only_identical_appended_section(self):
        proposal = {"title": "UPI operational notice", "source": RBI,
                    "patch": {"summary": "The notice describes a UPI operational change.", "scope": "UPI operators",
                              "status": "Operational notice", "locator": "Paragraph 2", "quote": "Public source quote"}}
        section = research.rendered_publication(proposal)
        comments = [{"user": {"login": BOT, "type": "Bot"}, "body": research.receipt(BASE, HEAD)}]
        allowed = [research.SOURCE_GUIDE, research.SOURCE_LEDGER]
        with patch.object(research.core, "run", return_value="Previous content\n"), patch.object(
            research.core, "read", return_value="Previous content" + section,
        ):
            self.assertTrue(research.trusted_publication(BASE, HEAD, comments, BOT, allowed))
            self.assertTrue(research.trusted_publication(BASE, HEAD, comments, BOT, [*allowed, "public/llms-full.txt"]))
            self.assertFalse(research.trusted_publication(BASE, "c" * 40, comments, BOT, allowed))
            self.assertFalse(research.trusted_publication(BASE, HEAD, comments, BOT, [*allowed, "package.json"]))
            self.assertFalse(research.trusted_publication(BASE, HEAD, [], BOT, allowed))
        with patch.object(research.core, "run", return_value="Previous content\n"), patch.object(
            research.core, "read", return_value="Rewritten earlier content" + section,
        ):
            self.assertFalse(research.trusted_publication(BASE, HEAD, comments, BOT, allowed))

    def test_source_fetch_uses_official_markdown_for_cashfree_docs_only(self):
        source = "https://www.cashfree.com/docs/payments/online/webhooks/overview"
        with patch.object(research.core, "fetch_source") as fetch:
            research.fetch_public_source(source)
            fetch.assert_called_once_with(source + ".md", allow_markdown=True)
        with patch.object(research.core, "fetch_source") as fetch:
            research.fetch_public_source(RBI)
            fetch.assert_called_once_with(RBI)

    def test_evidence_prioritizes_exact_versions_over_generic_terms(self):
        generic = " ".join(f"Webhook documentation describes retry processing for case {n}." for n in range(30))
        caveat = "This feature is available on webhook versions starting 2025-01-01."
        options = research.evidence_options(generic + " " + caveat, "Webhook documentation and retry processing, 2025-01-01")
        self.assertIn(caveat, options.values())
        self.assertEqual(research.select_evidence({"evidence_id": "1"}, {"1": caveat}), caveat)

    def test_existing_cashfree_ledger_version_is_accepted_without_rewriting_ledger(self):
        rows = research.core.ledger_rows(research.find_record("UPI-005")[1], "UPI-005")
        original = rows["UPI-005-C4"][1][2]
        self.assertIn(">= 2025-01-01", original)
        normalized = research.proposal_ledger_claim(original)
        self.assertIn("at least 2025-01-01", normalized)
        self.assertTrue(research.plain(normalized, 600))

    def test_public_delta_must_preserve_existing_wording(self):
        self.assertTrue(research.additive_revision({"old": "Use event IDs", "new": "Use event IDs, with the documented version qualifier"}))
        self.assertFalse(research.additive_revision({"old": "Use event IDs", "new": "Change the existing control"}))

    def test_public_review_uses_portable_effort_with_existing_completion_limit(self):
        reply = json.dumps({"choices": [{"finish_reason": "stop", "message": {"content": "{}"}}]}).encode()
        sent = []

        def transport(request, timeout):
            sent.append(json.loads(request.data))
            return BytesIO(reply)

        fields = {"evidence_id"}
        with patch.dict(research.core.os.environ, {"OPENROUTER_API_KEY": "unit-test-only"}), patch.object(
            research.core, "urlopen", side_effect=transport,
        ):
            research.model(research.DRAFT, "draft", {}, fields)
            research.model(research.REVIEW, "review", {}, fields, review=True)
            research.core.model_result(research.DRAFT, "private", {}, research.core.schema(fields))

        self.assertEqual(sent[0]["reasoning"], {"max_tokens": 256, "exclude": True})
        self.assertEqual(sent[1]["reasoning"], {"effort": "low", "exclude": True})
        self.assertEqual(sent[1]["max_tokens"], 3000)
        self.assertEqual(sent[1]["response_format"]["type"], "json_schema")
        self.assertNotIn("reasoning", sent[2])
        self.assertTrue(sent[2]["provider"]["zdr"])
        self.assertEqual(sent[2]["provider"]["data_collection"], "deny")

    def test_reviewer_requires_source_quote(self):
        doc = "Introduction " + "a " * 4000 + "the original source shows the material changed wording."
        text = "the original source shows the material changed wording."
        self.assertIn(text, research.excerpt(doc, "", text))
        with self.assertRaises(research.core.Held):
            research.excerpt(doc, "", "No proof exists for this fabricated source quote.")


if __name__ == "__main__":
    unittest.main()
