# 7. Coalition Partners and Settlement

> One programme, several businesses. Members earn at any partner and redeem at any partner, so money has to move between the partners behind the scenes. Most multi-partner programmes that fail, fail here. All figures are a worked example.

## 1. When a coalition is worth it

| Signal | Coalition helps | Coalition hurts |
|---|---|---|
| Visit frequency | Your customers visit rarely, partners add reasons to earn | You already see members weekly |
| Reward range | Your own rewards are narrow | Your product is the reward members want |
| Data | Partners agree what is shared | Partners compete for the same basket |
| Size | No single partner could fund a programme alone | One partner would dominate issuance |

A coalition needs an operator: one party that runs the platform, holds the ledger and settles between partners. The operator can be one of the partners or a separate company.

## 2. The 4 roles

| Role | Does | Carries |
|---|---|---|
| Operator | Runs the platform, the ledger and settlement | The liability for unredeemed points |
| Issuing partner | Awards points on its sales | The cost of points it issues |
| Redeeming partner | Accepts points as payment | Stock or service given, until reimbursed |
| Member | Earns and redeems anywhere | Nothing. The member should never see the plumbing |

Most partners are both issuers and redeemers. The balance between the two is what settlement measures.

## 3. Partner pricing

Two prices make a coalition work.

| Price | Paid by | Paid to | Example |
|---|---|---|---|
| Issue price | Issuing partner | Operator | 0.012 per point issued |
| Redemption reimbursement | Operator | Redeeming partner | 0.010 per point redeemed |
| Operator margin | Difference between the two | Operator | 0.002 per point |

| Decision | Options | Trade-off |
|---|---|---|
| Same issue price for all partners | Flat, or by category | Flat is simple. Low-margin categories such as fuel and grocery may need a lower price |
| Reimburse at face value or at cost | Face value, or a discount | Face value is fair to the partner. A discount shares the benefit of the extra visit |
| Who funds bonus campaigns | The partner running it, or a shared fund | Partner-funded is clean. A shared fund needs a governance rule |
| Who keeps breakage | Operator, issuer, or shared | Sharing with issuers rewards them for points that never cost anything. See [chapter 2](02-points-economics.md) |

## 4. A settlement, worked

One month, 3 partners. Issue price 0.012, reimbursement 0.010.

| Partner | Points issued | Points redeemed | Owes operator | Owed by operator | Net position |
|---|---|---|---|---|---|
| A, grocer | 400,000 | 150,000 | 4,800 | 1,500 | Pays 3,300 |
| B, fuel | 250,000 | 300,000 | 3,000 | 3,000 | Nil |
| C, cafe | 50,000 | 100,000 | 600 | 1,000 | Receives 400 |
| Total | 700,000 | 550,000 | 8,400 | 5,500 | Operator receives 2,900 |

Where the operator's 2,900 goes:

| Line | Calculation | Value |
|---|---|---|
| Reserve for points not yet redeemed | 150,000 x 0.010 | 1,500 |
| Operator margin | 700,000 x 0.002 | 1,400 |
| Total | 1,500 + 1,400 | 2,900 |

The reserve is not income. It is cash held against the liability, and it should sit where a partner or auditor can see it.

## 5. Settlement cycle

| Day | Step | Owner |
|---|---|---|
| Last day of month | Ledger cut-off at midnight in the programme time zone | Operator |
| Day 3 | Statement issued to each partner with a transaction file | Operator |
| Day 3 to 10 | Partner reconciles and raises disputes | Partner |
| Day 12 | Disputes resolved or carried forward | Both |
| Day 15 | Net payment made | Whoever owes |

| Design choice | Recommendation | Reason |
|---|---|---|
| Net or gross | Net | One payment per partner per cycle |
| Monthly or weekly | Monthly to start | Weekly only when a partner's cash position needs it |
| Pending points | Settle when points become available, not when earned | Avoids settling points that a refund will reverse |
| Currency | One settlement currency | Cross-border coalitions need an agreed rate source |

## 6. Reconciliation

Three records must agree before money moves.

| Record | Held by | Contains |
|---|---|---|
| Partner transaction file | Partner | Sales and redemptions as the till saw them |
| Ledger | Operator | Entries as posted. See [chapter 4](04-points-ledger.md) |
| Statement | Operator | Totals and the net position |

| Check | Rule |
|---|---|
| Count | Number of earn and redeem transactions matches per partner per day |
| Value | Points totals match within the agreed tolerance |
| Identity | Every ledger entry carries the partner transaction id |
| Timing | Transactions near midnight fall in the period of the ledger timestamp |
| Reversals | Each refund links to the original earn |

The ledger is the record of truth. A partner file that disagrees is a dispute to investigate, not a reason to edit an entry.

## 7. Disputes

| Dispute | Usual cause | Resolution |
|---|---|---|
| Partner shows fewer earns than the ledger | Duplicate posts after a timeout | Check idempotency keys. Reverse true duplicates |
| Partner shows more redemptions than the ledger | Offline redemptions not yet synced | Post late with the original timestamp. Settle next cycle |
| Points issued on a refunded sale | Refund not sent to the platform | Post the reversal. Adjust the next statement |
| Period mismatch | Different cut-off times | Use the ledger timestamp. State it in the contract |
| Suspected fraud at one outlet | Staff self-awarding points | Freeze settlement for that outlet. See [chapter 6](06-metrics-fraud-and-compliance.md) |

Pay the undisputed amount on time. Holding a whole payment over a small dispute is how partner relationships end.

## 8. Partner onboarding checklist

| Area | Agreed before launch |
|---|---|
| Commercial | Issue price, reimbursement price, minimum term, exclusivity by category |
| Rules | Earn rate, excluded items, promotion funding, return window |
| Technical | Integration method, transaction id format, retry and idempotency behaviour |
| Data | What member data the partner sees, consent wording, retention |
| Finance | Cycle, cut-off, tolerance, dispute window, bank details, tax treatment |
| Brand | How the programme is shown in store, who answers member questions |
| Exit | Notice period, treatment of points already issued, final settlement |

## 9. When a partner leaves

| Question | Recommended answer |
|---|---|
| Can members still spend points earned there? | Yes, at the remaining partners. The points belong to the member |
| Who funds those redemptions? | The reserve built from that partner's issue price |
| What notice do members get? | At least 30 days, with the last date to earn and redeem at that partner |
| What happens to the partner's data? | Returned or deleted under the data agreement |

## 10. Rules to write down

The coalition rules C-01 to C-08 are in the [business rules catalogue](05-business-rules-catalogue.md).

## 11. Common failure modes

| Failure | Early sign | Prevention |
|---|---|---|
| One partner issues, others redeem | A partner is a net receiver every month | Review prices by category every 6 months |
| Reserve spent as income | Operator cannot fund a redemption spike | Hold the reserve in a separate account |
| Statements nobody trusts | Disputes on every cycle | Send the transaction file with every statement |
| Slow settlement | Small partners stop accepting redemptions | Fixed payment day, undisputed amounts always paid |
| Members confused about who to ask | Complaints passed between partners | One support channel, owned by the operator |
