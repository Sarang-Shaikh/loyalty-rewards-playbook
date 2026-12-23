# loyalty-economics

The formulas from the Loyalty and Rewards Playbook as plain JavaScript functions. No dependencies. Use it in a pricing spreadsheet replacement, a back-office tool or a quick script when someone asks what a programme will cost.

## Install

The package is published to GitHub Packages. Point the scope at the GitHub registry, then install.

    echo "@sarang-shaikh:registry=https://npm.pkg.github.com" >> .npmrc
    npm install @sarang-shaikh/loyalty-economics

GitHub Packages needs a personal access token with the read:packages scope, even for public packages. You can also copy [index.js](index.js) into your project. It is one file.

## Functions

| Function | Returns | Chapter |
|---|---|---|
| rewardRate(earnRate, pointValue) | Share of spend given back | [Chapter 2](../../02-points-economics.md) |
| programmeCost(input) | Member sales, points issued, reward cost, cost as a share of sales | [Chapter 2](../../02-points-economics.md) |
| breakEvenUplift(input) | Total cost, incremental sales needed, uplift needed | [Chapter 2](../../02-points-economics.md) |
| liability(outstandingPoints, costPerPoint, expectedRedemptionRate) | Expected cost of outstanding points | [Chapter 2](../../02-points-economics.md) |
| visitsToFirstReward(rewardPoints, earnRate, averageSpend) | Visits before the first reward | [Chapter 1](../../01-programme-design.md) |
| settle(partners, issuePrice, reimbursement) | Net position per coalition partner | [Chapter 7](../../07-coalition-and-settlement.md) |

## Example

    const loyalty = require('@sarang-shaikh/loyalty-economics');

    const cost = loyalty.programmeCost({
      members: 10000,
      spendPerMember: 600,
      earnRate: 1,
      costPerPoint: 0.01,
      redemptionRate: 0.8,
    });
    // cost.rewardCost is 48000, cost.costShareOfSales is 0.008

    const even = loyalty.breakEvenUplift({
      rewardCost: cost.rewardCost,
      runningCost: 24000,
      grossMargin: 0.3,
      memberSales: cost.memberSales,
    });
    // even.incrementalSales is 240000, even.upliftNeeded is 0.04

    loyalty.liability(2500000, 0.01, 0.8);      // 20000
    loyalty.visitsToFirstReward(60, 1, 12);     // 5

## Rules

| Rule | Behaviour |
|---|---|
| Rates | Passed as decimals. 80% is 0.8 |
| Bad input | Throws TypeError for a non-number and RangeError for a value out of range |
| Rounding | Only settle rounds, to 2 decimal places. Other functions return the raw number |
| Currency | None assumed. Use one currency per call |

## Test

    node test.js

7 tests. Each one checks a figure printed in the playbook, so the code and the chapters cannot drift apart.
