import io
import os
import unittest

from liability_model import project, write_csv

HERE = os.path.dirname(os.path.abspath(__file__))


class LiabilityModelTest(unittest.TestCase):
    def test_twelve_months_by_default(self):
        self.assertEqual([row["month"] for row in project()], list(range(1, 13)))

    def test_points_issued_matches_chapter_2(self):
        rows = project()
        self.assertEqual(rows[0]["points_issued"], 500000)
        self.assertEqual(sum(row["points_issued"] for row in rows), 6000000)

    def test_outstanding_reconciles_every_month(self):
        opening = 0
        for row in project(monthly_expiry_share=0.02):
            closing = opening + row["points_issued"] - row["points_redeemed"] - row["points_expired"]
            self.assertEqual(row["points_outstanding"], closing)
            opening = closing

    def test_liability_formula(self):
        for row in project():
            expected = row["points_outstanding"] * row["cost_per_point"] * row["expected_redemption_rate"]
            self.assertAlmostEqual(row["liability"], expected, places=2)

    def test_higher_earn_rate_raises_liability(self):
        self.assertGreater(project(earn_rate=2.0)[-1]["liability"], project()[-1]["liability"])

    def test_higher_breakage_lowers_liability(self):
        self.assertLess(project(expected_redemption_rate=0.6)[-1]["liability"], project()[-1]["liability"])

    def test_faster_redemption_lowers_outstanding_points(self):
        self.assertLess(
            project(monthly_redemption_share=0.30)[-1]["points_outstanding"],
            project()[-1]["points_outstanding"],
        )

    def test_unknown_input_is_rejected(self):
        with self.assertRaises(KeyError):
            project(earn_rte=2.0)

    def test_committed_csv_matches_the_model(self):
        buffer = io.StringIO()
        write_csv(project(), buffer)
        with open(os.path.join(HERE, "points-liability.csv"), encoding="utf-8") as handle:
            self.assertEqual(handle.read(), buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
