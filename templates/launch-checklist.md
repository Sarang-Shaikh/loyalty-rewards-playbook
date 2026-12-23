# Template: Launch Checklist

> 40 checks before a loyalty programme goes live. Copy the file and tick each item or give it an owner and a date. An unticked item with no owner is a reason not to launch.

## 1. Programme and economics

- [ ] The behaviour the programme should change is written in one sentence
- [ ] The first reward is reachable in 3 to 5 visits
- [ ] Finance has approved the cost model and the break-even uplift
- [ ] The liability method is agreed with finance and the auditor
- [ ] A holdout group is defined and will be assigned at join
- [ ] Success and stop criteria are written down

## 2. Rules

- [ ] Every rule in the catalogue has a decision
- [ ] Returns and refunds are decided, including points already spent
- [ ] Promotion stacking is decided
- [ ] Expiry period and reminder timing are decided
- [ ] Earn caps and manual adjustment limits are set
- [ ] The 8 edge cases have been tested and match the expected results

## 3. Ledger and platform

- [ ] Entries are append-only. No update or delete permission exists on the ledger
- [ ] Balances are calculated from entries
- [ ] A repeated request with the same key posts once
- [ ] A refund creates a linked reversal
- [ ] The expiry job has run in a test environment
- [ ] The 5 daily integrity checks run and alert someone
- [ ] Earn and redeem have been load tested at peak trading volume
- [ ] There is a way to trade if the platform is down, and to post later

## 4. Member experience

- [ ] A new member can join in under a minute
- [ ] A member can see their balance and progress without asking staff
- [ ] Redemption at the till has been tested by real staff
- [ ] Messages have been read on a phone by someone outside the team
- [ ] There is one named support channel and it is staffed
- [ ] A member can leave the programme and have their profile deleted

## 5. Legal and compliance

- [ ] Terms and conditions are published and cover expiry, changes and closure
- [ ] Consent for marketing is separate from joining
- [ ] Privacy notice covers what is collected and who it is shared with
- [ ] Legal has confirmed whether stored-value or gift card rules apply
- [ ] Tax treatment of rewards is confirmed with finance
- [ ] Minimum age rule is enforced at join

## 6. Fraud and controls

- [ ] Manual point adjustments need a second approver above a set value
- [ ] An outlet-level earn report runs daily
- [ ] Velocity limits are set per member and per staff login
- [ ] Staff accounts cannot award points to their own membership

## 7. Operations

- [ ] Staff have been trained and have a one-page guide at the till
- [ ] Managers know how to handle a disputed balance
- [ ] A weekly review is in the calendar with a named owner
- [ ] A rollback plan exists: how to pause earning without losing balances

## Sign-off

| Role | Confirms | Name | Date |
|---|---|---|---|
| Product owner | Sections 1, 2 and 4 | To be completed | To be completed |
| Engineering lead | Section 3 | To be completed | To be completed |
| Finance lead | Economics, liability and controls | To be completed | To be completed |
| Legal or compliance | Section 5 | To be completed | To be completed |
| Operations lead | Section 7 | To be completed | To be completed |

## References

| Section | Chapter |
|---|---|
| Programme and economics | [Chapter 1](../01-programme-design.md) and [chapter 2](../02-points-economics.md) |
| Rules | [Chapter 5](../05-business-rules-catalogue.md) |
| Ledger and platform | [Chapter 3](../03-platform-architecture.md) and [chapter 4](../04-points-ledger.md) |
| Legal, fraud and metrics | [Chapter 6](../06-metrics-fraud-and-compliance.md) |

This checklist is a working aid, not legal advice. Rules on privacy, stored value and consumer terms differ by country.
