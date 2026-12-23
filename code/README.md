# Reference points ledger

A small, tested implementation of the ledger described in [chapter 4](../04-points-ledger.md). About 170 lines of Python, standard library only. It is a reference for the rules, not a production system: there is no database, no concurrency control and no authentication.

## What it shows

| Rule from chapter 4 | Where in the code | Test |
|---|---|---|
| Balance is derived from entries | Ledger.balance | test_balance_is_sum_of_entries |
| Burn soonest expiry first | Ledger.redeem | test_burn_takes_soonest_expiry_first |
| Reversal is a new linked entry | Ledger.reverse_earn | test_refund_after_spend_goes_negative |
| Negative balance repaid by the next earn | Ledger.earn | test_next_earn_repays_debt |
| Same idempotency key posts once | Ledger.earn, redeem, reverse_earn | test_same_key_posts_once |
| Cannot spend more than available | Ledger.redeem | test_cannot_redeem_more_than_available |
| Expired points cannot be spent | Ledger.available | test_expired_points_cannot_be_spent |
| Expiry posts an entry, never edits | Ledger.expire | test_expiry_job_posts_an_entry |
| Daily integrity checks | Ledger.check_integrity | Asserted in 4 tests |

## Run it

    cd code
    python -m unittest -v

9 tests, no dependencies. They run on every push through the Tests workflow.

## Use it

    from datetime import date
    from ledger import Ledger

    ledger = Ledger()
    ledger.earn("m1", 200, date(2026, 1, 3), date(2027, 1, 3), "order-1", "k1")
    ledger.earn("m1", 300, date(2026, 2, 10), date(2027, 2, 10), "order-2", "k2")
    ledger.earn("m1", 100, date(2026, 3, 1), date(2026, 6, 1), "promo-1", "k3", bonus=True)
    ledger.redeem("m1", 400, date(2026, 3, 20), "reward-1", "k4")
    ledger.balance("m1")          # 200

    ledger.reverse_earn("m1", "order-2", date(2026, 4, 2), "k5")
    ledger.balance("m1")          # -100: the member had already spent refunded points
    ledger.check_integrity()      # [] means healthy

This is the worked example from chapter 4, row for row.

## Design notes

| Choice | Reason |
|---|---|
| Entries are frozen dataclasses | An entry cannot be edited after posting |
| No stored balance | Nothing to drift out of step with the entries |
| Lots carry their own expiry date | Points earned on different days expire on different days |
| Debt is tracked per member | Keeps the invariant: balance = points in lots minus debt |
| Redemption checks before it burns | A failed redemption posts nothing |

## What a production version adds

- A database with the ledger table append-only at the permission level
- A unique index on the idempotency key
- Row locking or serialisable transactions around redeem
- Pending and available states through the return window
- Rule versions recorded against each entry
- Events published after each post
