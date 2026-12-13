"""Regression tests for defects the editorial gate must detect."""

import datetime as dt
import unittest

from check_content import check_metadata, check_readme


class ContentChecks(unittest.TestCase):
    def test_duplicate_and_unsorted_entries(self):
        text = "\n".join([
            "- 🌍 [Zed](https://example.org/tool) – A tool.",
            "- 🌍 [Alpha](https://example.org/tool/) – Another listing.",
        ])
        errors = check_readme(text)
        self.assertTrue(any("alphabetical" in e for e in errors))
        self.assertTrue(any("duplicate" in e for e in errors))

    def test_url_deduplication_preserves_path_case(self):
        text = "\n".join([
            "- 🌍 [Alpha](https://example.org/Tool) – First tool.",
            "- 🌍 [Beta](https://example.org/tool) – Second tool.",
        ])
        self.assertEqual(check_readme(text), [])
        gh_dup = "\n".join([
            "- 🌍 [Alpha](https://github.com/Owner/Repo) – First tool.",
            "- 🌍 [Beta](https://github.com/owner/repo) – Second tool.",
        ])
        self.assertTrue(any("duplicate" in e for e in check_readme(gh_dup)))

    def test_blank_line_or_paragraph_does_not_reset_order(self):
        for separator in ["", "Contextual paragraph."]:
            text = "\n".join([
                "- 🌍 [Zed](https://example.org/zed) – A tool.",
                separator,
                "- 🌍 [Alpha](https://example.org/alpha) – Another tool.",
            ])
            self.assertTrue(any("alphabetical" in e for e in check_readme(text)), separator)

    def test_heading_starts_a_new_list(self):
        text = "\n".join([
            "- 🌍 [Zed](https://example.org/zed) – A tool.",
            "",
            "### Next section",
            "",
            "- 🌍 [Alpha](https://example.org/alpha) – Another tool.",
        ])
        self.assertEqual(check_readme(text), [])

    def test_linked_list_items_need_standard_marker_format(self):
        for line in ["- [Tool](https://example.org/tool) – A tool.",
                     "* 🌍 [Tool](https://example.org/tool) – A tool.",
                     "  - 🌍 [Tool](https://example.org/tool) – A nested tool.",
                     "- **[Bold Tool](https://example.org/tool)** – Unmarked bold link outside news."]:
            self.assertTrue(any("marker" in e for e in check_readme(line)), line)

    def test_news_and_navigation_items_are_valid(self):
        text = "\n".join([
            "## Contents",
            "- [Latest Updates](#latest-updates)",
            "",
            "## Latest Updates",
            "- **2026-09-16 · [Release](https://example.org/release)** – Release notes.",
        ])
        self.assertEqual(check_readme(text, today=dt.date(2026, 9, 17)), [])

    def test_latest_updates_enforces_cap_order_length_and_date(self):
        overflow = "\n".join([
            "## Latest Updates",
            "- **2026-12-11 · [One](https://example.org/1)** – First.",
            "- **2026-12-10 · [Two](https://example.org/2)** – Second.",
            "- **2026-12-09 · [Three](https://example.org/3)** – Third.",
            "- **2026-12-08 · [Four](https://example.org/4)** – Fourth.",
        ])
        self.assertTrue(any("at most 3" in e for e in check_readme(overflow, today=dt.date(2026, 12, 13))))

        unsorted = "\n".join([
            "## Latest Updates",
            "- **2026-12-01 · [Old](https://example.org/1)** – Older.",
            "- **2026-12-10 · [New](https://example.org/2)** – Newer.",
        ])
        self.assertTrue(any("newest-first" in e for e in check_readme(unsorted, today=dt.date(2026, 12, 13))))

        future = "\n".join([
            "## Latest Updates",
            "- **2026-12-20 · [Future](https://example.org/1)** – Not yet.",
        ])
        self.assertTrue(any("future-dated" in e for e in check_readme(future, today=dt.date(2026, 12, 13))))

        too_long = "\n".join([
            "## Latest Updates",
            "- **2026-12-10 · [Long](https://example.org/1)** – " + ("x" * 300) + ".",
        ])
        self.assertTrue(any("exceeds" in e for e in check_readme(too_long, today=dt.date(2026, 12, 13))))

    def test_contents_anchor_must_match_heading(self):
        text = "\n".join([
            "## Contents",
            "- [Missing](#does-not-exist)",
            "",
            "## Real Section",
        ])
        self.assertTrue(any("Contents anchor" in e for e in check_readme(text)))

    def test_body_horizontal_rules_rejected(self):
        text = "## Section\n\n---\n\nText."
        self.assertTrue(any("horizontal rules" in e for e in check_readme(text)))

    def test_official_marker_rejects_lookalike_domains(self):
        self.assertTrue(check_readme("- 🧠 [Tool](https://mistral.ai.evil.example/tool) – A tool."))

    def test_valid_resource(self):
        self.assertEqual(check_readme("- 🧠 [SDK](https://github.com/mistralai/client-python) – Official SDK."), [])

    def test_future_or_stale_reviews_fail(self):
        data = {"last_reviewed": "2026-09-04", "max_age_days": 31,
                "audit": "audits/2026-09-04.md", "link_exceptions": []}
        text = "Last editorial review: 2026-09-04. See [audit](audits/2026-09-04.md)."
        for today in [dt.date(2026, 9, 3), dt.date(2026, 10, 6)]:
            self.assertTrue(check_metadata(data, text, today))
        self.assertEqual(check_metadata(data, text, dt.date(2026, 9, 4)), [])

    def test_mismatched_readme_audit_link_fails(self):
        data = {"last_reviewed": "2026-09-04", "max_age_days": 31,
                "audit": "audits/2026-09-04.md", "link_exceptions": []}
        text = "Last editorial review: 2026-09-04. See [audit](audits/2026-08-28.md)."
        self.assertTrue(any("audit link" in e for e in check_metadata(data, text, dt.date(2026, 9, 4))))

    def test_expired_exception_fails(self):
        data = {"last_reviewed": "2026-09-04", "max_age_days": 31,
                "audit": "audits/2026-09-04.md", "link_exceptions": [{
                    "url": "https://example.org", "reason": "Login",
                    "evidence": "https://example.org/help",
                    "checked_at": "2026-08-27", "expires_on": "2026-09-03"}]}
        text = "Last editorial review: 2026-09-04. See [audit](audits/2026-09-04.md)."
        self.assertTrue(check_metadata(data, text, dt.date(2026, 9, 4)))

    def test_exception_can_outlive_one_unmerged_weekly_review(self):
        def data(expires_on):
            return {"last_reviewed": "2026-09-04", "max_age_days": 31,
                    "audit": "audits/2026-09-04.md", "link_exceptions": [{
                        "url": "https://example.org", "reason": "Runner 403",
                        "evidence": "https://example.org/run",
                        "checked_at": "2026-09-04", "expires_on": expires_on}]}
        text = "Last editorial review: 2026-09-04. See [audit](audits/2026-09-04.md)."
        self.assertEqual(check_metadata(data("2026-09-18"), text, dt.date(2026, 9, 16)), [])
        self.assertTrue(check_metadata(data("2026-09-19"), text, dt.date(2026, 9, 16)))


if __name__ == "__main__":
    unittest.main()
