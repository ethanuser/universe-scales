import contextlib
import io
import unittest

from scripts.dataset.audit_content import report_source_triage, source_triage


class SourceTriageTests(unittest.TestCase):
    def test_repo_and_malformed_urls_are_not_web_sources(self):
        sources = [{"url": "repo://dataset/raw/example.json"}, {"url": "https://[invalid/"}]
        self.assertEqual(source_triage({"sources": sources}), "no_web_source")

    def test_wikipedia_only_checks_subdomains_but_not_url_prefixes(self):
        sources = [{"url": "https://en.wikipedia.org/wiki/Pressure"}]
        self.assertEqual(source_triage({"sources": sources}), "wikipedia_only")
        sources.append({"url": "https://wikipedia.org.example.com/pressure"})
        self.assertEqual(source_triage({"sources": sources}), "incomplete_trace")

    def test_documented_trace_requires_named_web_url_basis_and_locator(self):
        trace = {"source_url": "https://agency.example/record", "source_basis": "Ten samples"}
        record = {"facts": {"source_trace": trace}}
        self.assertEqual(source_triage(record), "incomplete_trace")
        trace["source_locator"] = "Table 1"
        self.assertEqual(source_triage(record), "documented_trace")
        trace["source_url"] = "https://en.wikipedia.org/wiki/Pressure"
        record["sources"] = [{"url": "https://agency.example/record"}]
        self.assertEqual(source_triage(record), "incomplete_trace")

    def test_report_counts_each_record_once_without_claiming_validation(self):
        records = [
            {"dimension_slug": "mass", "label": "Reference"},
            {"dimension_slug": "mass", "sources": [{"url": "https://example.com/unit"}]},
        ]
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            report_source_triage(records, 1)
        report = stdout.getvalue()
        self.assertIn("not a review", report)
        self.assertIn("mass\t1\t0\t1\t0", report)
        self.assertIn("mass/Reference: no_web_source", report)


if __name__ == "__main__":
    unittest.main()
