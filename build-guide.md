# Build Guide: From Idea to Live Programme in 10 Steps

> The working path through this playbook. Each step has one decision to make, one thing to produce, and a test for when you are done. Follow it in order the first time.

## The path at a glance

| Stage | Step | You decide | You produce | Typical effort |
|---|---|---|---|---|
| Decide | 1 | Should we run a programme at all? | Go or no-go with a reason | Half a day |
| Decide | 2 | Which mechanic? | One-page programme brief | 1 day |
| Decide | 3 | Can we afford it? | Cost model and break-even uplift | 1 day |
| Design | 4 | What are the rules? | Completed rules catalogue | 2 to 3 days |
| Design | 5 | How do members join, earn and redeem? | Member journey and channel choice | 2 days |
| Design | 6 | How will we know it works? | Metrics, holdout group, pilot plan | 1 day |
| Build | 7 | Build, buy or start manual? | Architecture and platform choice | 2 to 5 days |
| Build | 8 | Is the ledger safe? | Ledger design and passing tests | 1 to 2 weeks |
| Launch | 9 | Are we ready? | Signed launch checklist | 2 days |
| Run | 10 | Keep, change or stop? | Monthly review | 2 hours a month |

A small team can reach a live pilot in about 8 weeks. A plan is at the end of this page.

## Step 1. Decide whether to run a programme

| Item | Detail |
|---|---|
| Question | What customer behaviour do we want to change, and would customers change it for a reward? |
| Do | Write the behaviour in one sentence: one more visit a month, a bigger basket, a second category |
| Read | [Chapter 1](01-programme-design.md), section on programme types |
| Done when | You can name the behaviour, the customers and how you would measure it |
| Stop if | Purchases are once every few years, or you cannot identify a returning customer |

## Step 2. Choose the mechanic

| Item | Detail |
|---|---|
| Question | Points, stamps, tiers, cashback, paid membership or a coalition? |
| Do | Design the reward first. Then work back to how it is earned |
| Read | [Chapter 1](01-programme-design.md) |
| Use | [Programme brief template](templates/programme-brief.md) |
| Done when | The brief fits on one page and the first reward is reachable in 3 to 5 visits |

## Step 3. Cost it

| Item | Detail |
|---|---|
| Question | What does it cost, and what uplift pays for it? |
| Do | Fill in the 6 numbers. Calculate annual cost, break-even uplift and liability |
| Read | [Chapter 2](02-points-economics.md) |
| Use | [Liability model](models/README.md) |
| Done when | Finance has seen the break-even uplift and you can say where it will come from |
| Stop if | The reward rate is above a third of gross margin with no clear reason |

## Step 4. Write the rules

| Item | Detail |
|---|---|
| Question | What happens in every case a member or a cashier can create? |
| Do | Go through the catalogue rule by rule and record your decision against each ID |
| Read | [Chapter 5](05-business-rules-catalogue.md) |
| Done when | Every rule has a decision and an owner, and the 8 edge cases have expected results |
| Watch for | Returns, promotion stacking and expiry. These cause most disputes after launch |

## Step 5. Design the member journey

| Item | Detail |
|---|---|
| Question | How does a member join in under a minute, and how do they see their balance? |
| Do | Map join, earn, check balance, redeem and get help. Pick the channel members already use |
| Read | [Chapter 1](01-programme-design.md) and [chapter 3](03-platform-architecture.md) |
| Done when | A new member can join and earn at the counter without staff explaining it |
| Watch for | An app nobody installs. Messaging, a wallet pass or a phone number at the till often does better |

## Step 6. Decide how you will prove it

| Item | Detail |
|---|---|
| Question | How will we know the programme caused the change? |
| Do | Set targets for 4 or 5 metrics. Reserve a holdout group before the first offer is sent |
| Read | [Chapter 6](06-metrics-fraud-and-compliance.md) |
| Use | [Pilot plan template](templates/pilot-plan.md) |
| Done when | Success and stop criteria are written down and agreed before launch |

## Step 7. Choose how to build

| Item | Detail |
|---|---|
| Question | Build, buy, or run the pilot by hand? |
| Do | List the components you need. Decide which you buy and which you own |
| Read | [Chapter 3](03-platform-architecture.md) |
| Done when | You have a component diagram, an integration list and the 6 non-functional requirements agreed |

| Situation | Sensible start |
|---|---|
| Pilot in 1 to 5 locations | Receipt capture or staff confirmation. No point-of-sale integration |
| Online store | A loyalty app from your commerce platform's marketplace |
| Many locations, one point-of-sale system | Buy a platform with a connector for that system |
| Loyalty is the product you sell | Build the ledger and rules engine. Buy messaging and identity |

## Step 8. Get the ledger right

| Item | Detail |
|---|---|
| Question | Can we explain every point in every balance? |
| Do | Use an append-only ledger with lots, linked reversals and idempotency keys |
| Read | [Chapter 4](04-points-ledger.md) |
| Use | [Reference ledger](code/README.md), 9 tests you can port to your own stack |
| Done when | The 5 daily integrity checks pass and a refund after a redemption behaves as the rules say |
| Buying a platform? | Ask the vendor the same questions: how are reversals stored, and can a balance be rebuilt from entries? |

## Step 9. Launch

| Item | Detail |
|---|---|
| Question | Is anything unsafe, unlawful or untested? |
| Do | Work through the checklist. Start with a pilot, not every location |
| Use | [Launch checklist](templates/launch-checklist.md) |
| Read | [Chapter 6](06-metrics-fraud-and-compliance.md), compliance questions |
| Done when | Every item is ticked or has a named owner and a date |

## Step 10. Run and review

| Item | Detail |
|---|---|
| Question | Keep, change or stop? |
| Do | Review the same numbers every month against the holdout group |
| Read | [Chapter 6](06-metrics-fraud-and-compliance.md) and [Breakage is not profit](articles/breakage-is-not-profit.md) |
| Done when | Each review ends with one decision and one owner |

| Signal | Likely cause | First thing to try |
|---|---|---|
| Low enrolment | Joining takes too long | Join with a phone number at the till |
| Members earn and never redeem | First reward is too far away | Lower the first threshold or add a welcome reward |
| Redemption high, no uplift | Rewarding visits that would happen anyway | Reward the next visit or a new category |
| Liability rising in a straight line | Members have stopped checking balances | Balance and expiry reminders |
| One outlet issues far more points | Staff awarding points to themselves | Fraud checks in chapter 6 |

## Running a coalition?

Add [chapter 7](07-coalition-and-settlement.md) after step 4. Partner pricing and settlement need to be agreed before any partner integrates.

## An 8-week plan to a pilot

| Week | Focus | Steps | Output |
|---|---|---|---|
| 1 | Decide | 1, 2, 3 | Programme brief and cost model |
| 2 | Rules | 4 | Completed rules catalogue |
| 3 | Journey and measurement | 5, 6 | Member journey and pilot plan |
| 4 | Platform | 7 | Architecture and platform choice |
| 5 | Build or configure | 8 | Earn and redeem working end to end |
| 6 | Build or configure | 8 | Returns, expiry and integrity checks passing |
| 7 | Readiness | 9 | Staff trained, terms published, checklist signed |
| 8 | Pilot live | 9, 10 | First members enrolled, first weekly review |

The plan is a starting point. A programme with a point-of-sale integration or several partners will take longer at weeks 4 to 6.

## New to the vocabulary?

See the [glossary](glossary.md).
