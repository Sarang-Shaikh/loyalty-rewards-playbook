# 8. Merchant of Record and Money Flows

> Every loyalty product eventually touches money: a reward is bought, points pay for part of a basket, a membership is charged monthly. The question that decides your regulatory load, your tax position and who answers a chargeback is simple to ask and easy to get wrong: who is the seller? This chapter covers merchant of record (MoR) and the concepts that sit next to it.

## 1. The concepts on one page

| Concept | Plain meaning | Why a loyalty team cares |
|---|---|---|
| Merchant of record (MoR) | The legal seller in a transaction. Its name is on the card statement. It owns tax, refunds, disputes and fraud loss | If you sell rewards, memberships or gift cards, someone is the MoR. Decide who on purpose |
| Payment facilitator (payfac) | A platform that lets sub-merchants accept payments under its master account. The sub-merchant stays the seller | Lets a loyalty platform add payments without becoming the seller of its merchants' goods |
| Principal or agent | An accounting test: do you control the good before it reaches the customer, or arrange for someone else to supply it? | Decides whether you report the full reward value as revenue or only your fee |
| Issuer | The party that creates a balance and owes its value | The points issuer carries the liability in [chapter 2](02-points-economics.md) |
| Programme operator | The party that runs the ledger and the rules | May or may not be the issuer. In a coalition it settles between partners. See [chapter 7](07-coalition-and-settlement.md) |
| Closed loop | Value that can be spent only with the issuer | Usually the lightest regulatory treatment |
| Open loop | Value that can be spent at unrelated merchants | Usually regulated as a payment product |
| Stored value | A balance bought with money and spent later, such as a gift card or app wallet | Money in, so different rules from points earned for free |
| Safeguarding or trust account | Customer funds held apart from the company's own money | Often required once you hold other people's money |
| Card-linked offer | A reward triggered when a member pays with an enrolled payment card | No till integration, and you never touch the payment |
| Co-brand card | A credit card carrying a programme's brand, issued by a bank that buys points | The bank pays for the points. Often the largest income line in a mature programme |
| Pay with points | Points used as tender at checkout | Someone must turn points into money for the merchant, and settle it |
| Interchange | The fee a merchant's bank pays the cardholder's bank on a card payment | What funds most card rewards. Where it is capped, card rewards are thinner |
| Chargeback | A card payment reversed by the cardholder's bank | Lands on the MoR. Points earned on that sale need reversing too |

## 2. Who is the merchant of record? 4 loyalty situations

| Situation | Likely MoR | What follows |
|---|---|---|
| A member earns points buying coffee | The cafe | The loyalty platform records the earn and never sees the money |
| A member redeems points for a product in your rewards catalogue | You, if you set the price and fulfil. The supplier, if you only pass the order on | Tax on the reward, refunds and delivery complaints follow the MoR |
| A member pays a monthly fee for a paid membership | Whoever charges the card: the brand, or a billing provider acting as MoR | Sales tax or GST on subscriptions, renewal rules, cancellation rights |
| A member pays part of a basket with points at a partner | The partner remains MoR for the sale. The operator reimburses the points part | Settlement between operator and partner, not a second sale |

A test that settles most arguments: whose name appears on the member's card statement, and who would the member blame if the item never arrived?

## 3. Three operating models for a loyalty platform

| Model | The platform | Regulatory load | Revenue recognised | Fits |
|---|---|---|---|---|
| Software only | Records earn and burn. Never holds money. Each merchant is MoR for its own sales and funds its own rewards | Lowest | Subscription or usage fee | Most loyalty SaaS, single-brand programmes |
| Facilitated payments | Adds payments through a payfac or a payment provider. Merchants remain MoR | Medium. Onboarding checks on merchants, card scheme rules | Fee plus a share of payment margin | Platforms that want pay-with-points or card-linked earn |
| Merchant of record | Sells rewards, gift cards or memberships in its own name | Highest. Tax registration, consumer law, disputes, possibly stored-value rules | Gross sale value if principal, fee if agent | Rewards marketplaces, coalition operators, paid memberships |

Start in the first column unless the product cannot work without money moving through you. Each step right adds revenue and adds obligations that do not go away.

## 4. Following the money: pay with points, worked

A member buys a 40.00 basket at a partner and pays 10.00 of it with 1,000 points. Reimbursement is 0.010 per point.

| Step | Money or points | Who |
|---|---|---|
| 1 | Basket of 40.00 rung up | Partner, as MoR for the whole sale |
| 2 | 1,000 points burned on the ledger | Operator |
| 3 | 30.00 charged to the member's card | Partner's payment provider |
| 4 | Partner is short 10.00 until settlement | Partner |
| 5 | 10.00 added to the amount owed to the partner on the next statement | Operator |
| 6 | Points earned on the 30.00 paid in money, none on the 10.00 paid in points | Operator, rule E-07 in [chapter 5](05-business-rules-catalogue.md) |

| Question to settle | Usual answer |
|---|---|
| Is tax charged on 40.00 or 30.00? | Depends on whether the points part is treated as a discount or as payment. Ask a tax adviser in each country |
| What if the member returns the item? | 30.00 back to the card, 1,000 points back to their lots |
| What if the card payment is charged back? | The partner carries the 30.00. The operator reverses the earn |
| Who funds the 10.00? | The operator's reserve, built from the issue price partners paid |

## 5. Points, stored value and where the line sits

| Feature | Points earned on spend | Purchased stored value |
|---|---|---|
| How the member gets it | Free, as a reward | Pays money for it |
| Cash-out | Almost never | Sometimes required by law on small balances |
| Expiry | Set by programme terms | Often limited by gift card or consumer law |
| Accounting | A promise attached to a sale. Part of the sale price is deferred | Deferred revenue until spent, with breakage recognised over time |
| Regulation | Mostly consumer and privacy law | May fall under payments, e-money or stored-value rules |

| Design choice | Pushes you towards regulation |
|---|---|
| Members can buy points with money | Yes |
| Points can be transferred between members | Yes |
| Points can be converted to cash | Yes |
| Points can be spent at unrelated merchants | Yes |
| Points only earned on purchases and spent with the issuer | No |

Each yes is a feature someone will ask for. Take each one to a lawyer before it reaches a roadmap.

## 6. Co-brand cards and card-linked offers

| Mechanic | How it works | Who pays for the points | Integration |
|---|---|---|---|
| Co-brand card | A bank issues a card in the programme's brand. Spend on the card earns programme points | The bank buys points from the programme, funded by interchange, interest and fees | Commercial contract and a points-posting file |
| Card-linked offer | The member enrols a card they already hold. A matching transaction triggers the reward | The merchant funding the offer | A card-linking provider. No change at the till |
| Bank points transfer | A bank's own points convert into programme points | The bank, at a negotiated rate | A conversion feed and a settlement |

Selling points to a bank is why some programmes earn more than the business they started in. [Chapter 9](09-programmes-to-study.md) has two examples.

## 7. Questions to answer before you build

| # | Question | Owner |
|---|---|---|
| 1 | For each transaction type, who is the merchant of record? | Product and legal |
| 2 | Does the platform ever hold money that belongs to members or merchants? | Finance |
| 3 | If yes, where is it held and is it separated from company funds? | Finance and legal |
| 4 | Are we principal or agent on rewards we supply? | Finance and auditor |
| 5 | Which party charges tax on a redemption, and on what value? | Tax adviser |
| 6 | Who handles a refund or a chargeback, and how are points reversed? | Product |
| 7 | Can members buy, transfer or cash out points? | Product and legal |
| 8 | In which countries do we operate, and does the answer to 1 to 7 change in any of them? | Legal |

## 8. Common mistakes

| Mistake | Consequence | Avoid by |
|---|---|---|
| Becoming MoR by accident | Tax and dispute obligations nobody planned for | Writing down the seller for every flow before launch |
| Letting members top up a wallet | A payments licence question arrives after launch | Deciding stored value on purpose, with advice |
| Reporting gross reward value as revenue when acting as agent | Restated accounts | Agreeing principal or agent with the auditor early |
| Mixing member funds with company funds | Serious trouble if the company fails | A separate account from day 1 |
| No reversal path for chargebacks | Points kept on sales that were never paid | Linking every earn to a payment reference |

## Scope

This chapter explains concepts so that product and engineering teams can ask better questions. Payments, tax and stored-value law differs by country and changes often. It is not legal, tax or accounting advice.
