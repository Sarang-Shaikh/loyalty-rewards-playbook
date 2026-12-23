# 2. Points Economics

> A loyalty programme is a pricing decision with a balance sheet attached. Cost it before you launch it. All figures here are a worked example.

## 1. The 6 numbers

| # | Number | Definition | Example |
|---|---|---|---|
| 1 | Earn rate | Points issued per dollar spent | 1 point per 1.00 |
| 2 | Point value | What a point is worth to the member at redemption | 0.01 |
| 3 | Reward rate | Earn rate x point value | 1% of spend |
| 4 | Cost per point | What a redeemed point costs the business | 0.01 for a discount, less for own product |
| 5 | Breakage | Share of issued points never redeemed | 20% |
| 6 | Redemption rate | 1 minus breakage | 80% |

## 2. Annual cost, worked

| Line | Calculation | Value |
|---|---|---|
| Members | Given | 10,000 |
| Spend per member per year | Given | 600 |
| Member sales | 10,000 x 600 | 6,000,000 |
| Points issued | 6,000,000 x 1 | 6,000,000 |
| Face value of points | 6,000,000 x 0.01 | 60,000 |
| Expected redemptions | 60,000 x 80% | 48,000 |
| Programme cost as share of member sales | 48,000 / 6,000,000 | 0.8% |

## 3. Break-even uplift

The programme pays for itself when the extra gross margin it creates exceeds its cost.

| Line | Calculation | Value |
|---|---|---|
| Reward cost | From section 2 | 48,000 |
| Platform and running cost | Given | 24,000 |
| Total cost | 48,000 + 24,000 | 72,000 |
| Gross margin | Given | 30% |
| Incremental sales needed | 72,000 / 30% | 240,000 |
| Uplift needed on member sales | 240,000 / 6,000,000 | 4.0% |

If you cannot explain where a 4% uplift will come from, more visits or a bigger basket, change the design.

## 4. Cost per point depends on the reward

| Reward | Face value | Cost to business | Cost per point at 1,000 points |
|---|---|---|---|
| 10.00 discount | 10.00 | 10.00 | 0.0100 |
| Own product, 30% cost of goods | 10.00 | 3.00 | 0.0030 |
| Partner voucher bought at 15% off | 10.00 | 8.50 | 0.0085 |
| Free delivery | 10.00 | 6.00 | 0.0060 |

Rewarding in your own product is usually the cheapest way to deliver perceived value.

## 5. Liability

Unredeemed points are a promise. Finance will want it measured.

**Liability = outstanding points x cost per point x expected redemption rate**

| Line | Value |
|---|---|
| Outstanding points at period end | 2,500,000 |
| Cost per point | 0.01 |
| Expected redemption rate | 80% |
| Liability | 20,000 |

| Lever | Effect on liability | Effect on members |
|---|---|---|
| Shorter expiry | Down | Negative if abrupt |
| Expiry reminders | Up, more redemption | Positive |
| Cheaper reward options | Down per point | Neutral if value is still felt |
| Higher redemption threshold | Down | Negative, first reward is further away |

Accounting treatment varies by standard and jurisdiction. Agree it with your finance team and auditor before launch.

## 6. Breakage is not free money

| Breakage | Reading |
|---|---|
| Under 10% | Highly engaged, and expensive. Check cost |
| 10 to 30% | Healthy range for most retail programmes |
| Over 40% | Members are not engaged. The programme is not changing behaviour |

## 7. Sensitivity

Programme reward cost as a share of member sales.

| Reward rate | Breakage 10% | Breakage 20% | Breakage 30% |
|---|---|---|---|
| 1% | 0.90% | 0.80% | 0.70% |
| 2% | 1.80% | 1.60% | 1.40% |
| 5% | 4.50% | 4.00% | 3.50% |

## 8. Questions finance will ask

| Question | Have ready |
|---|---|
| What is the maximum exposure if everyone redeems? | Outstanding points x cost per point |
| How do you know it is incremental? | Control group that is not enrolled or not messaged |
| What happens to points if we close the programme? | Terms and conditions, notice period |
| Who can issue points manually? | Role limits and an approval log |

## 9. The liability model as a CSV

Section 5 gives the liability at one point in time. [models/points-liability.csv](models/points-liability.csv) projects it over 12 months so you can change an input and watch it move. Figures are illustrative and use the same example as this chapter.

| Column | Meaning |
|---|---|
| month | Period number, 1 to 12 |
| members | Active members earning in the month |
| member_sales | Members x monthly spend |
| earn_rate | Points issued per 1.00 spent |
| points_issued | Member sales x earn rate |
| points_redeemed | Share of the opening balance redeemed in the month |
| points_expired | Share of the opening balance that expired in the month |
| points_outstanding | Opening balance + issued - redeemed - expired |
| cost_per_point | What a redeemed point costs the business |
| expected_redemption_rate | 1 minus expected breakage |
| reward_cost | Points redeemed x cost per point |
| liability | Points outstanding x cost per point x expected redemption rate |

| Month | Points outstanding | Liability |
|---|---|---|
| 1 | 500,000 | 4,000 |
| 6 | 1,933,315 | 15,467 |
| 12 | 2,521,056 | 20,168 |

Month 12 lands close to the 2,500,000 points and 20,000 liability used in section 5. To test your own numbers, run the script described in the [model guide](models/README.md).
