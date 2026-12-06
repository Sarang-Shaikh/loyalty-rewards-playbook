# 6. Metrics, Fraud and Compliance

> How to know the programme works, how it gets abused, and what the law will ask of it.

## 1. Metrics

| Metric | Formula | Healthy sign |
|---|---|---|
| Enrolment rate | Members / eligible customers | Rising, then flat |
| Active rate | Members with 1+ transaction in 90 days / members | 40% or more |
| Participation rate | Sales linked to a member / total sales | 50% or more for retail |
| Redemption rate | Points redeemed / points issued | 60 to 90% |
| Time to first redemption | Median days from joining to first burn | Under 60 days |
| Visit frequency lift | Member visits per month vs matched non-members | Positive and stable |
| Basket lift | Member basket vs non-member basket | Positive after removing self-selection |
| Reward cost ratio | Reward cost / member sales | Within the costed rate |
| Liability | Outstanding points x cost per point x redemption rate | Tracked monthly |
| 90-day retention | Members active in days 91 to 180 / members active in days 1 to 90 | Above the non-member rate |

Targets are starting points. Set your own from a baseline.

## 2. Proving it is incremental

Members are your best customers already. Comparing members with non-members flatters the programme.

| Method | How | Strength |
|---|---|---|
| Holdout group | 5 to 10% of members receive no offers | Strong |
| Before and after per member | Same people, 6 months each side of joining | Medium. Seasonality distorts it |
| Matched cohorts | Non-members with similar prior spend | Medium |
| Store-level test | Programme in some stores first | Strong for launches |

## 3. Fraud patterns

| # | Pattern | Signal | Control |
|---|---|---|---|
| 1 | Staff scan their own card on customer sales | 1 member, many transactions, 1 till | Daily earn cap, staff account flag |
| 2 | Receipt reuse | Same receipt submitted twice | Hash the receipt. Reject duplicates |
| 3 | Edited receipt image | Totals do not match line items | OCR consistency checks, merchant confirmation |
| 4 | Buy, redeem, refund | Refund shortly after a redemption | Pending period, negative balance rule |
| 5 | Account takeover | New device, then immediate redemption | One-time code on redemption, alert on change |
| 6 | Multiple accounts for sign-up bonuses | Many accounts, 1 device or address | 1 account per verified number |
| 7 | Promotion stacking exploit | Unusually high points per dollar | Stacking rule, cap per transaction |
| 8 | Back-office abuse | Manual adjustments by 1 user | Approval by a second person, monthly review |

## 4. Fraud controls by layer

| Layer | Control |
|---|---|
| Identity | Verified mobile number, one-time code for redemption |
| Rules | Caps per day and per transaction, pending period |
| Ledger | Idempotency keys, linked reversals, no edits |
| Monitoring | Velocity alerts, top-earner review, adjustment report |
| People | Dual approval, staff accounts flagged, access review |

## 5. Compliance topics

Requirements differ by country. Treat this as a list of questions to take to legal and finance, not as legal advice.

| Topic | Question to answer |
|---|---|
| Privacy | What personal data is collected, on what basis, and how is it deleted on request? |
| Marketing consent | Is consent to messages separate from joining, and is opting out easy? |
| Messaging rules | Do WhatsApp, SMS and email sends meet local spam and platform rules? |
| Consumer law | Are terms clear on expiry, changes and closure? Is notice of change adequate? |
| Accounting | How is the points liability measured and when is breakage recognised? |
| Tax | How are rewards treated for sales tax and for the member? |
| Stored value | Could points or credit be treated as a regulated stored-value or payment product? |
| Minors | What is the minimum age and how is it enforced? |
| Security | Is member data in scope for ISO 27001, SOC 2 or a local standard? |

## 6. Terms and conditions checklist

- [x] How points are earned and what is excluded
- [x] Point value and how it can change
- [x] Expiry rule in 1 sentence
- [x] What happens on refund
- [x] Notice period for changes and closure
- [x] Account suspension grounds
- [x] Privacy notice linked

## 7. Monthly review pack

| Section | Content |
|---|---|
| Health | Active rate, participation, redemption rate |
| Value | Frequency and basket lift against the holdout |
| Cost | Reward cost ratio, liability movement |
| Risk | Fraud alerts, manual adjustments, complaints |
| Next | 1 change to test next month |
