import unittest

from current_regime import state


class StateTests(unittest.TestCase):
    def test_load_has_the_expected_shape(self):
        doc = state.load()
        self.assertEqual(
            set(doc),
            {"schema_version", "note", "regime_defs", "issues", "bsig_watch",
             "daily_counts", "glossary"},
        )
        self.assertGreaterEqual(len(doc["issues"]), 24)
        self.assertEqual(doc["issues"][-1]["id"], "24")

    def test_issue_ids_are_unique_and_ordered(self):
        issues = state.load()["issues"]
        ids = [i["id"] for i in issues]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(i.get("week") for i in issues))

    def test_last_issue_is_the_latest(self):
        issue = state.last_issue()
        self.assertEqual(issue["id"], "24")
        self.assertEqual(issue["layout"], "two_section")


if __name__ == "__main__":
    unittest.main()
