# :gift: Loyalty and Rewards Playbook

[![Docs check](https://github.com/Sarang-Shaikh/loyalty-rewards-playbook/actions/workflows/docs-check.yml/badge.svg)](https://github.com/Sarang-Shaikh/loyalty-rewards-playbook/actions/workflows/docs-check.yml)
[![Tests](https://github.com/Sarang-Shaikh/loyalty-rewards-playbook/actions/workflows/tests.yml/badge.svg)](https://github.com/Sarang-Shaikh/loyalty-rewards-playbook/actions/workflows/tests.yml)
![Steps](https://img.shields.io/badge/build%20guide-10%20steps-0F766E?style=flat-square)
![Chapters](https://img.shields.io/badge/chapters-10-0F766E?style=flat-square)
![Rules](https://img.shields.io/badge/business%20rules-52-2563EB?style=flat-square)
![Templates](https://img.shields.io/badge/templates-3-2563EB?style=flat-square)

A working guide for anyone building a loyalty or rewards product: a cafe owner planning a stamp card, a product manager writing requirements for a points platform, or a founder building loyalty as the product. It takes you from the first decision to a live pilot, with templates to fill in, a cost model to run and reference code to test against.

## Start here

| You have | Do this | You get |
|---|---|---|
| 15 minutes | Read the [build guide](build-guide.md) overview and the 8 principles below | The whole path and the mistakes to avoid |
| 1 day | Fill in the [programme brief](templates/programme-brief.md) and run the [liability model](models/README.md) | A one-page design with its cost |
| 8 weeks | Follow the [build guide](build-guide.md) step by step | A live pilot with a way to prove it works |

## The 10 steps

| Stage | Step | Output | Where |
|---|---|---|---|
| Decide | 1. Should we run a programme? | Go or no-go | [Build guide](build-guide.md) |
| Decide | 2. Choose the mechanic | Programme brief | [Chapter 1](01-programme-design.md), [template](templates/programme-brief.md) |
| Decide | 3. Cost it | Cost model, break-even uplift | [Chapter 2](02-points-economics.md), [model](models/README.md) |
| Design | 4. Write the rules | Completed rules catalogue | [Chapter 5](05-business-rules-catalogue.md) |
| Design | 5. Design the member journey | Journey and channel choice | [Chapter 1](01-programme-design.md), [chapter 3](03-platform-architecture.md) |
| Design | 6. Decide how to prove it | Metrics and pilot plan | [Chapter 6](06-metrics-fraud-and-compliance.md), [template](templates/pilot-plan.md) |
| Build | 7. Build, buy or start manual | Architecture | [Chapter 3](03-platform-architecture.md) |
| Build | 8. Get the ledger right | Ledger design, passing tests | [Chapter 4](04-points-ledger.md), [code](code/README.md) |
| Launch | 9. Launch | Signed checklist | [Template](templates/launch-checklist.md) |
| Run | 10. Run and review | Monthly decision | [Chapter 6](06-metrics-fraud-and-compliance.md) |

## Chapters

| # | Chapter | Answers | Contains |
|---|---|---|---|
| 1 | :dart: [Programme design](01-programme-design.md) | Which mechanic fits this business? | 7 programme types, 5 design decisions, tier design, a one-page programme brief |
| 2 | :abacus: [Points economics](02-points-economics.md) | What will it cost and when does it pay back? | Cost model, break-even uplift, liability formula, sensitivity table, 12-month model |
| 3 | :building_construction: [Platform architecture](03-platform-architecture.md) | What has to be built? | Component diagram, earn flow, 7 events, 6 non-functional requirements |
| 4 | :ledger: [Points ledger](04-points-ledger.md) | How are points stored safely? | 6 tables, 7 entry types, a worked ledger, expiry job, 5 daily integrity checks |
| 5 | :scroll: [Business rules catalogue](05-business-rules-catalogue.md) | What decisions must be written down? | 52 rules across earn, burn, expiry, tiers, returns, membership and coalition, plus 8 edge cases |
| 6 | :bar_chart: [Metrics, fraud and compliance](06-metrics-fraud-and-compliance.md) | Is it working, is it being abused, is it lawful? | 10 metrics, 4 incrementality methods, 8 fraud patterns, 9 compliance questions |
| 7 | :handshake: [Coalition partners and settlement](07-coalition-and-settlement.md) | How does money move between partners? | Partner pricing, a worked settlement, reconciliation checks, disputes, onboarding checklist |
| 8 | :bank: [Merchant of record and money flows](08-merchant-of-record-and-money-flows.md) | Who is the seller, and who holds the money? | 14 concepts, 3 operating models, pay with points worked, points against stored value, 8 questions |
| 9 | :mag: [Programmes to study](09-programmes-to-study.md) | How do the best-known programmes make money? | 5 teardowns with strategy, reported economics and lessons: Starbucks, Qantas, Tesco, Delta, Flybuys |
| 10 | :books: [How to read loyalty case studies](10-how-to-read-loyalty-case-studies.md) | What should I read, and what should I believe? | Source ranking, 10 questions, where numbers hide in an annual report, a worksheet, a reading list |

## Tools and templates

| Item | Use it to | What it is |
|---|---|---|
| :world_map: [Build guide](build-guide.md) | Follow the path in order | 10 steps, each with a decision, an output and a done test, plus an 8-week plan |
| :page_facing_up: [Programme brief](templates/programme-brief.md) | Design the programme on one page | Template with a worked cafe example |
| :test_tube: [Pilot plan](templates/pilot-plan.md) | Agree success and stop criteria before launch | Template with 6 metrics and a week 8 decision table |
| :white_check_mark: [Launch checklist](templates/launch-checklist.md) | Check readiness | 40 checks across 7 areas, with sign-off |
| :chart_with_upwards_trend: [Liability model](models/README.md) | See what moves the liability | 12-month CSV and a Python script to rerun it with your inputs. 9 tests |
| :snake: [Reference points ledger](code/README.md) | Test your ledger rules | Python implementation of chapter 4. 9 tests, no dependencies |
| :package: [loyalty-economics](packages/loyalty-economics/README.md) | Use the formulas in your own code | JavaScript package on GitHub Packages. 6 functions, 7 tests, no dependencies |
| :book: [Glossary](glossary.md) | Look up a term | 42 terms in plain language, each linked to its chapter |
| :memo: [Breakage is not profit](articles/breakage-is-not-profit.md) | Argue for redemption with finance | Article |

## Pick your route

| If you are | Start with | Then |
|---|---|---|
| New to loyalty | [Build guide](build-guide.md) | [Glossary](glossary.md) |
| Deciding whether to launch a programme | Chapter 1 | Chapter 2 |
| Writing requirements for a platform | Chapter 5 | Chapters 3 and 4 |
| Building or selecting a platform | Chapter 3 | Chapter 4 and the reference ledger |
| Running a live programme | Chapter 6 | Chapter 2 |
| Setting up a multi-partner programme | Chapter 7 | Chapter 5, rules C-01 to C-08 |
| Adding payments, a wallet or a rewards store | Chapter 8 | Chapter 6 |
| Studying how other programmes work | Chapter 9 | Chapter 10 |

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

## Run the code

    git clone https://github.com/Sarang-Shaikh/loyalty-rewards-playbook.git
    cd loyalty-rewards-playbook
    cd code && python -m unittest -v && cd ..
    cd models && python liability_model.py --earn-rate 2

Python 3.9 or later. No packages to install.

## Use it and improve it

| You want to | Do this |
|---|---|
| Use a template | Copy the file into your own workspace and replace the example column |
| Ask a question | Post in [Discussions, Q&A](https://github.com/Sarang-Shaikh/loyalty-rewards-playbook/discussions/categories/q-a) |
| Report an error | Open an [issue](https://github.com/Sarang-Shaikh/loyalty-rewards-playbook/issues) |
| Suggest a chapter, rule or term | Open an issue first, then see [CONTRIBUTING.md](CONTRIBUTING.md) |
| Share how you used it | Post in [Discussions, Show and tell](https://github.com/Sarang-Shaikh/loyalty-rewards-playbook/discussions/categories/show-and-tell). Real cases make the guide better |
| Suggest what comes next | Vote in [Discussions, Ideas](https://github.com/Sarang-Shaikh/loyalty-rewards-playbook/discussions/categories/ideas) |
| Take on a challenge | Pick an open issue whose title starts with Challenge. Each one has a clear finish line |

## Scope and limits

Figures are worked examples. Accounting, tax, privacy and stored-value rules differ by country, so chapter 6 lists the questions to take to your legal and finance teams. It is not legal or accounting advice.

## Related

- [Treatly case study](https://github.com/Sarang-Shaikh/case-studies/blob/main/own-products/treatly.md): WhatsApp-native loyalty and offers
- [Loyalty platform: AWS and compliance](https://github.com/Sarang-Shaikh/case-studies/blob/main/client-work/loyalty-aws-compliance.md): a greenfield B2B2C loyalty platform
- [WhatsApp Business Platform requirements](https://github.com/Sarang-Shaikh/ba-systems-toolkit/blob/main/guides/whatsapp-business-platform-requirements.md)
- [web3-product-playbook](https://github.com/Sarang-Shaikh/web3-product-playbook): includes a tokenised cafe loyalty case

## Author

[Sarang Shaikh](https://github.com/Sarang-Shaikh), AI/ML Product Lead and Technical Business and Systems Analyst, Sydney. Loyalty, payments and stored-value platforms have been a thread through 16+ years of product work. [LinkedIn](https://www.linkedin.com/in/sarangshaikh/)
