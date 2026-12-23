# 5. Business Rules Catalogue

> 52 rules a loyalty platform has to answer. Use it as a requirements checklist: for each rule, write your decision. Values shown are a worked example.

## Earn

| ID | Rule | Example decision |
|---|---|---|
| E-01 | Base earn rate | 1 point per 1.00 spent |
| E-02 | What spend counts | Product value after discounts, before tax and delivery |
| E-03 | Rounding | Down to a whole point per transaction |
| E-04 | Excluded items | Gift cards, tobacco, delivery fees |
| E-05 | Minimum spend | None |
| E-06 | Promotion stacking | Best single multiplier applies, plus fixed bonuses |
| E-07 | Earning on redemptions | No points on the part paid with points |
| E-08 | Retroactive claims | Within 30 days with a receipt |
| E-09 | Pending period | 14 days, matching the return window |
| E-10 | Daily earn cap | 5 transactions per member per day |

## Burn

| ID | Rule | Example decision |
|---|---|---|
| B-01 | Minimum redemption | 500 points |
| B-02 | Redemption increments | 100 points |
| B-03 | Point value | 0.01 per point |
| B-04 | Part payment with points | Allowed, up to 50% of the basket |
| B-05 | Burn order | Soonest expiry first |
| B-06 | Cancel a redemption | Within 24 hours if the reward is unused |
| B-07 | Out-of-stock reward | Points returned in full, same lot dates |
| B-08 | Redemption channel | In store, online and on WhatsApp |

## Expiry

| ID | Rule | Example decision |
|---|---|---|
| X-01 | Expiry model | Rolling: 12 months from earn date |
| X-02 | Activity extension | None. Each lot keeps its own date |
| X-03 | Reminder | 14 days and 3 days before |
| X-04 | Bonus point expiry | 90 days |
| X-05 | Reinstatement | Once per member, within 30 days, by request |
| X-06 | Account closure | Points forfeited after 30 days notice |

## Tiers

| ID | Rule | Example decision |
|---|---|---|
| T-01 | Qualification measure | Tier credits, 1 per 1.00, separate from points |
| T-02 | Qualification period | Rolling 12 months |
| T-03 | Thresholds | Silver 500, Gold 1,000 |
| T-04 | Upgrade timing | Immediate |
| T-05 | Downgrade timing | At annual review, with a 90-day soft landing |
| T-06 | Refund effect | Tier credits reversed. No immediate downgrade |
| T-07 | Earn multiplier by tier | Silver 1.25x, Gold 1.5x |

## Returns and reversals

| ID | Rule | Example decision |
|---|---|---|
| R-01 | Full refund | All points from the order reversed |
| R-02 | Partial refund | Points reversed in proportion to refunded value |
| R-03 | Points already spent | Balance may go negative. Future earns repay it |
| R-04 | Refund of a points-paid order | Points returned to their original lots |
| R-05 | Exchange | No reversal if value is equal |

## Membership

| ID | Rule | Example decision |
|---|---|---|
| M-01 | Identifier | Mobile number, verified by one-time code |
| M-02 | Minimum age | 16, or as local law requires |
| M-03 | One account per person | Enforced on mobile number |
| M-04 | Account merge | By an agent after an identity check |
| M-05 | Household pooling | Up to 4 members, 1 owner |
| M-06 | Transfer of points | Not allowed outside a household |
| M-07 | Consent | Marketing consent separate from programme terms |
| M-08 | Deletion request | Profile erased, ledger kept in anonymised form for accounting |

## Coalition and settlement

Only for multi-partner programmes. See [chapter 7](07-coalition-and-settlement.md).

| ID | Rule | Example decision |
|---|---|---|
| C-01 | Issue price | 0.012 per point, paid by the issuing partner |
| C-02 | Redemption reimbursement | 0.010 per point, paid to the redeeming partner |
| C-03 | Settlement cycle | Monthly and net. Statement by day 3, payment by day 15 |
| C-04 | Record of truth | The operator ledger. Differences under 0.5% of a partner's monthly points are accepted |
| C-05 | Dispute window | 7 days from the statement. Undisputed amounts are paid on time |
| C-06 | Breakage | Value of expired points stays in the operator reserve, reviewed yearly |
| C-07 | Category exclusivity | 1 partner per category per region |
| C-08 | Partner exit | 90 days notice. Members keep their points and redeem at remaining partners |

## Edge cases to test

| # | Scenario | Expected |
|---|---|---|
| 1 | Same transaction posted twice | 1 earn entry |
| 2 | Refund after points were redeemed | Negative balance per R-03 |
| 3 | Redemption at 23:59, expiry at 00:00 | Redemption wins if started before midnight |
| 4 | Promotion ends while the basket is open | Rule version at payment time applies |
| 5 | Offline till posts 2 days late | Earn date is the purchase date |
| 6 | Member downgrades mid-order | Tier at payment time applies |
| 7 | Two devices redeem the same points | 1 succeeds, 1 fails cleanly |
| 8 | Partial refund on a multi-promo order | Reversal follows the points each line earned |
