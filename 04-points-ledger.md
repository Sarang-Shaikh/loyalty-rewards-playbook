# 4. Points Ledger and Data Model

> Points are money-like. Store them the way money is stored: as entries that are never edited, only added to.

## 1. Principles

| # | Principle | Why |
|---|---|---|
| 1 | Append only | An edited balance cannot be audited |
| 2 | Balance is derived | Balance = sum of entries. A stored balance is a cache |
| 3 | Every entry has a source | Order, promotion, adjustment or expiry job |
| 4 | Idempotent posting | Tills and webhooks retry. The same event must post once |
| 5 | Reversal, never deletion | A refund creates a new negative entry linked to the original |
| 6 | Lots with expiry dates | Points earned on different days expire on different days |

## 2. Core tables

| Table | Key fields | Notes |
|---|---|---|
| member | member_id, status, tier, joined_at, consent | 1 row per person |
| ledger_entry | entry_id, member_id, type, points, lot_id, source_type, source_id, idempotency_key, created_at | Append only |
| point_lot | lot_id, member_id, points_issued, points_remaining, earned_at, expires_at | 1 lot per earn event |
| redemption | redemption_id, member_id, reward_id, points, status | Links to burn entries |
| rule_version | rule_id, version, effective_from, effective_to, definition | The rule that produced an entry |
| adjustment | adjustment_id, entry_id, reason, requested_by, approved_by | Manual changes |

## 3. Entry types

| Type | Sign | Created by | Example |
|---|---|---|---|
| EARN | + | Purchase | +120 for order 5531 |
| BONUS | + | Promotion | +100 double-points weekend |
| REDEEM | - | Redemption | -500 for reward R-12 |
| REVERSE_EARN | - | Refund | -120 linked to the EARN entry |
| REVERSE_REDEEM | + | Cancelled redemption | +500 linked to the REDEEM entry |
| EXPIRE | - | Expiry job | -80 from lot L-204 |
| ADJUST | + or - | Back office, with approval | +50 goodwill |

## 4. Worked example

| # | Date | Type | Points | Lot | Balance |
|---|---|---|---|---|---|
| 1 | 3 Jan | EARN | +200 | L-1, expires 3 Jan next year | 200 |
| 2 | 10 Feb | EARN | +300 | L-2, expires 10 Feb next year | 500 |
| 3 | 1 Mar | BONUS | +100 | L-3, expires 1 Jun | 600 |
| 4 | 20 Mar | REDEEM | -400 | Takes 100 from L-3, 200 from L-1, 100 from L-2 | 200 |
| 5 | 2 Apr | REVERSE_EARN | -300 | Order behind L-2 refunded. L-2 has 200 left | -100 |

Row 4 burns the lot that expires soonest first. Row 5 shows the hard case: the member already spent points from a refunded order, so the balance goes negative.

## 5. Negative balance policy

| Option | Behaviour | Fits |
|---|---|---|
| Allow negative | Next earns repay the debt | Most retail programmes |
| Reduce the refund | Refund amount is cut by the value of spent points | Where terms allow it and it is disclosed |
| Block the refund path | Manual review | High-value rewards only |

Pick 1, write it in the terms, and test it.

## 6. Burn order

| Rule | Detail |
|---|---|
| Soonest expiry first | Protects the member from losing points |
| Then oldest earned first | Tie-breaker |
| Bonus lots may be restricted | Some promotions limit what bonus points buy |

## 7. Expiry job

| Step | Action |
|---|---|
| 1 | 14 days before: raise points.expiring, send a reminder |
| 2 | On the day: post EXPIRE for points_remaining in each due lot |
| 3 | Set points_remaining to 0 through the entry, never by hand |
| 4 | Raise points.expired for finance |

## 8. Integrity checks, daily

| Check | Rule | Tolerance |
|---|---|---|
| Balance | Cached balance = sum of ledger entries per member | 0 |
| Lots | Sum of points_remaining = balance, for members with a positive balance | 0 |
| Duplicates | No 2 entries share an idempotency key | 0 |
| Orphans | Every REVERSE entry links to an original | 0 |
| Adjustments | Every ADJUST has an approver different from the requester | 0 |

## 9. Pending vs available

| State | Meaning | Moves when |
|---|---|---|
| Pending | Earned, not yet spendable | Return window closes, e.g. 14 days |
| Available | Spendable | Redeemed, reversed or expired |

Holding points as pending through the return window removes most negative-balance cases.
