# :gift: Loyalty and Rewards Playbook

[![Docs check](https://github.com/Sarang-Shaikh/loyalty-rewards-playbook/actions/workflows/docs-check.yml/badge.svg)](https://github.com/Sarang-Shaikh/loyalty-rewards-playbook/actions/workflows/docs-check.yml)
![Chapters](https://img.shields.io/badge/chapters-6-0F766E?style=flat-square)
![Rules](https://img.shields.io/badge/business%20rules-44-2563EB?style=flat-square)
![Worked examples](https://img.shields.io/badge/worked%20examples-every%20chapter-475569?style=flat-square)

How to design and build a loyalty and rewards platform, from choosing the mechanic to running the ledger. Written for product managers, business analysts and founders who have to make the decisions, not only describe them.

## Chapters

| # | Chapter | Answers | Contains |
|---|---|---|---|
| 1 | :dart: [Programme design](01-programme-design.md) | Which mechanic fits this business? | 7 programme types, 5 design decisions, tier design, a one-page programme brief |
| 2 | :abacus: [Points economics](02-points-economics.md) | What will it cost and when does it pay back? | Cost model, break-even uplift, liability formula, sensitivity table |
| 3 | :building_construction: [Platform architecture](03-platform-architecture.md) | What has to be built? | Component diagram, earn flow, 7 events, 6 non-functional requirements |
| 4 | :ledger: [Points ledger](04-points-ledger.md) | How are points stored safely? | 6 tables, 7 entry types, a worked ledger, expiry job, 5 daily integrity checks |
| 5 | :scroll: [Business rules catalogue](05-business-rules-catalogue.md) | What decisions must be written down? | 44 rules across earn, burn, expiry, tiers, returns and membership, plus 8 edge cases |
| 6 | :bar_chart: [Metrics, fraud and compliance](06-metrics-fraud-and-compliance.md) | Is it working, is it being abused, is it lawful? | 10 metrics, 4 incrementality methods, 8 fraud patterns, 9 compliance questions |

## Code and articles

| Item | What it is |
|---|---|
| :snake: [Reference points ledger](code/README.md) | A tested Python implementation of chapter 4: append-only entries, lots, burn order, reversals, expiry. 9 unit tests, no dependencies |
| :memo: [Breakage is not profit](articles/breakage-is-not-profit.md) | Why counting on unredeemed points is a forecast that the programme will fail |

[![Tests](https://github.com/Sarang-Shaikh/loyalty-rewards-playbook/actions/workflows/tests.yml/badge.svg)](https://github.com/Sarang-Shaikh/loyalty-rewards-playbook/actions/workflows/tests.yml)

## Read in this order

| If you are | Start with | Then |
|---|---|---|
| Deciding whether to launch a programme | Chapter 1 | Chapter 2 |
| Writing requirements for a platform | Chapter 5 | Chapters 3 and 4 |
| Building or selecting a platform | Chapter 3 | Chapter 4 |
| Running a live programme | Chapter 6 | Chapter 2 |

## 8 principles

1. **Burn first, not earn first.** Design the redemption before the earning rules.
2. **Cost it against margin.** A reward rate above a third of gross margin needs a very good reason.
3. **The first reward must be near.** Reachable within 3 to 5 visits, or add an accelerator.
4. **Points are money-like.** Append-only ledger, derived balances, linked reversals.
5. **Breakage is not profit.** High breakage means the programme is not changing behaviour.
6. **Prove it is incremental.** Keep a holdout group from day 1.
7. **The channel is part of the product.** A programme nobody opens does not exist. Meet members where they already are.
8. **Start without a point-of-sale integration.** Receipt capture and merchant confirmation are enough for a pilot.

## Key formulas

| Measure | Formula |
|---|---|
| Reward rate | Earn rate x point value |
| Programme reward cost | Points issued x cost per point x redemption rate |
| Break-even incremental sales | Total programme cost / gross margin |
| Liability | Outstanding points x cost per point x expected redemption rate |
| Redemption rate | Points redeemed / points issued |

## Scope and limits

Figures are worked examples. Accounting, tax, privacy and stored-value rules differ by country, so chapter 6 lists the questions to take to your legal and finance teams. It is not legal or accounting advice.

## Related

- [Treatly case study](https://github.com/Sarang-Shaikh/case-studies/blob/main/own-products/treatly.md): WhatsApp-native loyalty and offers
- [Loyalty platform: AWS and compliance](https://github.com/Sarang-Shaikh/case-studies/blob/main/client-work/loyalty-aws-compliance.md): a greenfield B2B2C loyalty platform
- [WhatsApp Business Platform requirements](https://github.com/Sarang-Shaikh/ba-systems-toolkit/blob/main/guides/whatsapp-business-platform-requirements.md)
- [web3-product-playbook](https://github.com/Sarang-Shaikh/web3-product-playbook): includes a tokenised cafe loyalty case

## Author

[Sarang Shaikh](https://github.com/Sarang-Shaikh), AI/ML Product Lead and Technical Business and Systems Analyst, Sydney. Loyalty, payments and stored-value platforms have been a thread through 16+ years of product work. [LinkedIn](https://www.linkedin.com/in/sarangshaikh/)
