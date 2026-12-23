import unittest
from datetime import date

from ledger import InsufficientPoints, Ledger


def worked_example():
    """Rows 1 to 4 of the worked example in 04-points-ledger.md."""
    ledger = Ledger()
    ledger.earn("m1", 200, date(2026, 1, 3), date(2027, 1, 3), "order-1", "k1")
    ledger.earn("m1", 300, date(2026, 2, 10), date(2027, 2, 10), "order-2", "k2")
    ledger.earn("m1", 100, date(2026, 3, 1), date(2026, 6, 1), "promo-1", "k3", bonus=True)
    ledger.redeem("m1", 400, date(2026, 3, 20), "reward-1", "k4")
    return ledger


class LedgerTest(unittest.TestCase):
    def test_balance_is_sum_of_entries(self):
        ledger = worked_example()
        self.assertEqual(ledger.balance("m1"), 200)
        self.assertEqual(ledger.check_integrity(), [])

    def test_burn_takes_soonest_expiry_first(self):
        ledger = worked_example()
        remaining = {lot.source_id: lot.points_remaining for lot in ledger.lots}
        self.assertEqual(remaining, {"order-1": 0, "order-2": 200, "promo-1": 0})

    def test_refund_after_spend_goes_negative(self):
        ledger = worked_example()
        ledger.reverse_earn("m1", "order-2", date(2026, 4, 2), "k5")
        self.assertEqual(ledger.balance("m1"), -100)
        self.assertEqual(ledger.debt("m1"), 100)
        self.assertEqual(ledger.check_integrity(), [])

    def test_next_earn_repays_debt(self):
        ledger = worked_example()
        ledger.reverse_earn("m1", "order-2", date(2026, 4, 2), "k5")
        ledger.earn("m1", 250, date(2026, 4, 10), date(2027, 4, 10), "order-3", "k6")
        self.assertEqual(ledger.balance("m1"), 150)
        self.assertEqual(ledger.debt("m1"), 0)
        self.assertEqual(ledger.available("m1", date(2026, 4, 11)), 150)
        self.assertEqual(ledger.check_integrity(), [])

    def test_same_key_posts_once(self):
        ledger = Ledger()
        ledger.earn("m1", 120, date(2026, 1, 1), date(2027, 1, 1), "order-9", "dup")
        ledger.earn("m1", 120, date(2026, 1, 1), date(2027, 1, 1), "order-9", "dup")
        self.assertEqual(ledger.balance("m1"), 120)
        self.assertEqual(len(ledger.entries), 1)

    def test_cannot_redeem_more_than_available(self):
        ledger = Ledger()
        ledger.earn("m1", 100, date(2026, 1, 1), date(2027, 1, 1), "order-1", "k1")
        with self.assertRaises(InsufficientPoints):
            ledger.redeem("m1", 101, date(2026, 2, 1), "reward-1", "k2")
        self.assertEqual(ledger.balance("m1"), 100)

    def test_expired_points_cannot_be_spent(self):
        ledger = Ledger()
        ledger.earn("m1", 100, date(2026, 1, 1), date(2026, 4, 1), "promo-1", "k1", bonus=True)
        with self.assertRaises(InsufficientPoints):
            ledger.redeem("m1", 50, date(2026, 4, 1), "reward-1", "k2")

    def test_expiry_job_posts_an_entry(self):
        ledger = Ledger()
        ledger.earn("m1", 80, date(2026, 1, 1), date(2026, 4, 1), "promo-1", "k1", bonus=True)
        posted = ledger.expire(date(2026, 4, 1))
        self.assertEqual([e.points for e in posted], [-80])
        self.assertEqual(ledger.balance("m1"), 0)
        self.assertEqual(ledger.expire(date(2026, 4, 2)), [])
        self.assertEqual(ledger.check_integrity(), [])

    def test_members_are_isolated(self):
        ledger = Ledger()
        ledger.earn("m1", 100, date(2026, 1, 1), date(2027, 1, 1), "order-1", "k1")
        ledger.earn("m2", 40, date(2026, 1, 1), date(2027, 1, 1), "order-2", "k2")
        ledger.redeem("m1", 60, date(2026, 2, 1), "reward-1", "k3")
        self.assertEqual(ledger.balance("m1"), 40)
        self.assertEqual(ledger.balance("m2"), 40)


if __name__ == "__main__":
    unittest.main()
