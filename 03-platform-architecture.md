# 3. Platform Architecture

> The components every loyalty platform needs, how they talk, and where the hard problems are.

## 1. Components

```mermaid
flowchart LR
  subgraph Channels
    POS[Point of sale]
    WEB[E-commerce]
    MSG[WhatsApp, app, email]
  end
  subgraph Core
    API[Loyalty API]
    MEM[Member service]
    RULES[Rules engine]
    LEDGER[Points ledger]
    OFFERS[Offers and rewards catalogue]
    COMMS[Communications]
  end
  subgraph Support
    FRAUD[Fraud checks]
    DATA[Analytics store]
    ADMIN[Back office]
  end
  POS --> API
  WEB --> API
  MSG --> API
  API --> MEM
  API --> RULES
  RULES --> LEDGER
  RULES --> OFFERS
  LEDGER --> COMMS
  API --> FRAUD
  LEDGER -.-> DATA
  ADMIN --> RULES
  ADMIN --> LEDGER
```

| Component | Job | System of record for |
|---|---|---|
| Member service | Identity, consent, tier | Member profile |
| Rules engine | Decides points, tier changes and eligibility | Rule versions |
| Points ledger | Records every point movement | Balances |
| Offers and rewards catalogue | What can be earned and redeemed | Rewards and stock |
| Communications | Messages triggered by ledger and tier events | Message log |
| Fraud checks | Velocity and pattern rules before posting | Risk decisions |
| Back office | Manual adjustments, with limits and approval | Audit log |

## 2. Earn flow

| # | Step | Component | Note |
|---|---|---|---|
| 1 | Transaction event arrives with an idempotency key | API | Same key twice must post once |
| 2 | Member identified | Member service | Card, phone, QR, or receipt match |
| 3 | Fraud check | Fraud | Velocity, amount limits |
| 4 | Rules evaluated | Rules engine | Base earn, promotions, exclusions |
| 5 | Ledger entries posted | Ledger | Pending or available |
| 6 | Tier credits updated | Member service | Separate from spendable points |
| 7 | Member notified | Communications | Balance and distance to next reward |

## 3. Identifying the member without a point-of-sale integration

| Method | How | Trade-off |
|---|---|---|
| Receipt photo with OCR | Member sends a receipt on WhatsApp | No integration. Needs duplicate and tamper checks |
| QR at the counter | Staff or member scans | Fast. Needs staff habit |
| Phone number at checkout | Typed into the till | Simple. Slows the queue |
| Card-linked | Payment card enrolled, transactions matched | Seamless. Needs a scheme or bank partner |
| Merchant self-report | Merchant confirms the visit | Good for pilots only |

A full integration is not needed to start. Receipt OCR plus merchant confirmation covers a pilot.

## 4. Events to publish

| Event | Raised when | Consumers |
|---|---|---|
| points.earned | Earn entry posted | Comms, analytics |
| points.redeemed | Burn entry posted | Comms, finance, analytics |
| points.expiring | 14 days before expiry | Comms |
| points.expired | Expiry job posts | Finance, analytics |
| points.reversed | Refund or clawback | Comms, fraud |
| tier.changed | Qualification crossed | Comms, member service |
| member.lapsing | No activity for N days | Comms, offers |

## 5. Non-functional requirements

| ID | Requirement | Target |
|---|---|---|
| NFR-1 | Balance enquiry | Under 300 ms at p95 |
| NFR-2 | Earn posting at checkout | Under 1 s at p95, or accept offline and post later |
| NFR-3 | Availability of earn and redeem | 99.9% monthly |
| NFR-4 | Idempotent posting | 0 duplicate entries on retry |
| NFR-5 | Ledger accuracy | Balance equals the sum of entries, checked daily |
| NFR-6 | Audit | Every manual adjustment has a user, reason and approver |

## 6. Build, buy or both

| Option | Fits when | Risk |
|---|---|---|
| Buy a platform | Standard points and tiers, speed matters | Your rules must fit their model |
| Build the core | Loyalty is the product, or mechanics are unusual | Ledger and fraud are harder than they look |
| Buy the engine, build the experience | Most cases | Integration work is still real |

## 7. Hard problems, in order of pain

1. Refunds and partial refunds after points were spent.
2. Offline tills that post late and out of order.
3. Merging 2 accounts that belong to 1 person.
4. Rule changes mid-promotion.
5. Expiry at scale without surprising members.
