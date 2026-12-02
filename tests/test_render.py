import unittest

from current_regime import build_site, send_regime_email, state, validate_issue


class RenderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = state.load()
        cls.issue = state.get_issue("24")

    def test_site_has_two_sections_in_order(self):
        html = build_site.render_issue_page(self.doc, self.issue)
        self.assertIn("The big regime changes", html)
        self.assertIn("Smaller stories", html)
        self.assertIn("Briefs.", html)
        self.assertLess(html.index("The big regime changes"), html.index("Smaller stories"))

    def test_lead_is_huawei_and_fcc_is_smaller(self):
        html = build_site.render_issue_page(self.doc, self.issue)
        self.assertIn("A Brooklyn jury convicted Huawei", html)
        self.assertLess(html.index("A Brooklyn jury convicted Huawei"),
                        html.index("A federal judge blocks the FCC"))

    def test_email_plain_text_has_two_sections(self):
        text = send_regime_email.build_plain()
        self.assertIn("THE BIG REGIME CHANGES", text)
        self.assertIn("SMALLER STORIES", text)
        self.assertLess(text.index("THE BIG REGIME CHANGES"), text.index("SMALLER STORIES"))

    def test_reader_text_has_no_em_dashes(self):
        for where, text in validate_issue.reader_text(self.issue):
            self.assertNotIn("\u2014", text, where)

    def test_charts_are_single_series_with_sorted_points(self):
        sections = list(self.issue.get("regimes", {}).values())
        sections += [self.issue.get("commodities") or {}]
        for section in sections:
            chart = (section or {}).get("chart")
            if not chart:
                continue
            self.assertEqual(len(chart["series"]), 1)
            points = chart["series"][0]["points"]
            dates = [p[0] for p in points]
            self.assertEqual(dates, sorted(dates))


if __name__ == "__main__":
    unittest.main()
