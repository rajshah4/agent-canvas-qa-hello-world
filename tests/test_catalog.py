import unittest

from app.catalog import list_identities, summarize_identities


class CatalogTests(unittest.TestCase):
    def test_default_results_are_active_only(self) -> None:
        identities = list_identities()

        self.assertTrue(identities)
        self.assertTrue(all(item["status"] == "active" for item in identities))
        self.assertNotIn("agent-prod-legacy", {item["id"] for item in identities})

    def test_can_filter_active_agents_by_exact_risk_boundary(self) -> None:
        identities = list_identities(kind="agent", max_risk=3)
        ids = {item["id"] for item in identities}

        self.assertEqual(ids, {"agent-build-001", "agent-qa-001"})
        self.assertIn("agent-build-001", ids)

    def test_suspended_identities_are_explicit_opt_in(self) -> None:
        identities = list_identities(kind="agent", include_suspended=True)
        ids = {item["id"] for item in identities}

        self.assertIn("agent-prod-legacy", ids)

    def test_summary_counts_active_identities(self) -> None:
        self.assertEqual(
            summarize_identities(),
            {"active_total": 3, "active_agents": 2, "active_humans": 1},
        )


if __name__ == "__main__":
    unittest.main()

