# Points liability model

A 12-month projection of points issued, redeemed and outstanding, and the liability that results. Use it to answer the question finance will ask first: how big is the promise on the balance sheet, and what moves it?

All figures are illustrative. They use the worked example from [chapter 2](../02-points-economics.md): 10,000 members spending 50 a month, 1 point per 1.00, 0.01 per point.

## Files

| File | What it is |
|---|---|
| [points-liability.csv](points-liability.csv) | The default model, 12 monthly rows. Opens in any spreadsheet |
| [liability_model.py](liability_model.py) | Regenerates the CSV with your inputs. Python standard library only |
| [test_liability_model.py](test_liability_model.py) | 9 tests, including one that keeps the CSV in step with the script |

## Inputs

| Input | Default | Meaning |
|---|---|---|
| members | 10,000 | Active members earning each month |
| monthly-spend | 50 | Average spend per member per month |
| earn-rate | 1 | Points issued per 1.00 spent |
| cost-per-point | 0.01 | What a redeemed point costs the business |
| expected-redemption-rate | 0.80 | Share of points you expect to be redeemed. 1 minus breakage |
| monthly-redemption-share | 0.18 | Share of the opening balance redeemed each month |
| monthly-expiry-share | 0.00 | Share of the opening balance that expires each month. 0 in year 1 with a 12-month expiry |
| months | 12 | Periods to project |

## Columns

| Column | Calculation |
|---|---|
| month | Period number, 1 to 12 |
| members | Input |
| member_sales | members x monthly spend |
| earn_rate | Input |
| points_issued | member_sales x earn_rate |
| points_redeemed | Opening balance x monthly redemption share |
| points_expired | Opening balance x monthly expiry share |
| points_outstanding | Opening balance + issued - redeemed - expired |
| cost_per_point | Input |
| expected_redemption_rate | Input |
| reward_cost | points_redeemed x cost_per_point. The cash cost in the month |
| liability | points_outstanding x cost_per_point x expected_redemption_rate |

## Run it

    cd models
    python liability_model.py                      # default model
    python liability_model.py --earn-rate 2        # double the earn rate
    python liability_model.py --out my-model.csv   # write to a file
    python -m unittest -v                          # run the tests

## What the default model shows

| Month | Points outstanding | Liability | Reward cost in month |
|---|---|---|---|
| 1 | 500,000 | 4,000 | 0 |
| 3 | 1,246,200 | 9,970 | 1,638 |
| 6 | 1,933,315 | 15,467 | 3,146 |
| 12 | 2,521,056 | 20,168 | 4,436 |

The liability climbs fast and then flattens as monthly redemptions catch up with monthly issuance. A balance that keeps climbing in a straight line means members are not redeeming.

## Try these

| Change | Month 12 liability | Reading |
|---|---|---|
| Default | 20,168 | Baseline |
| --earn-rate 2 | 40,337 | Doubling the earn rate doubles the promise |
| --expected-redemption-rate 0.6 | 15,126 | Assuming more breakage shrinks the liability on paper only |
| --monthly-redemption-share 0.30 | 13,149 | Faster redemption lowers the balance and raises the monthly cash cost |

## Limits

This is a planning model. It applies redemption as a flat share of the opening balance and does not model individual lots, tiers or seasonality. The accounting treatment of loyalty points depends on the standard and the jurisdiction, so agree the method with your finance team and auditor.
