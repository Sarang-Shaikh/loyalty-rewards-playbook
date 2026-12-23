'use strict';

/**
 * Loyalty programme economics. Plain functions, no dependencies.
 * Formulas follow chapter 2 of the Loyalty and Rewards Playbook.
 */

function assertNumber(name, value, min, max) {
  if (typeof value !== 'number' || Number.isNaN(value)) {
    throw new TypeError(name + ' must be a number');
  }
  if (min !== undefined && value < min) throw new RangeError(name + ' must be at least ' + min);
  if (max !== undefined && value > max) throw new RangeError(name + ' must be at most ' + max);
}

/** Share of spend given back to the member. */
function rewardRate(earnRate, pointValue) {
  assertNumber('earnRate', earnRate, 0);
  assertNumber('pointValue', pointValue, 0);
  return earnRate * pointValue;
}

/** Annual reward cost of a programme. */
function programmeCost(input) {
  const { members, spendPerMember, earnRate, costPerPoint, redemptionRate } = input;
  assertNumber('members', members, 0);
  assertNumber('spendPerMember', spendPerMember, 0);
  assertNumber('earnRate', earnRate, 0);
  assertNumber('costPerPoint', costPerPoint, 0);
  assertNumber('redemptionRate', redemptionRate, 0, 1);
  const memberSales = members * spendPerMember;
  const pointsIssued = memberSales * earnRate;
  const rewardCost = pointsIssued * costPerPoint * redemptionRate;
  return {
    memberSales,
    pointsIssued,
    rewardCost,
    costShareOfSales: memberSales === 0 ? 0 : rewardCost / memberSales,
  };
}

/** Incremental sales needed for the programme to pay for itself. */
function breakEvenUplift(input) {
  const { rewardCost, runningCost, grossMargin, memberSales } = input;
  assertNumber('rewardCost', rewardCost, 0);
  assertNumber('runningCost', runningCost, 0);
  assertNumber('grossMargin', grossMargin, 0, 1);
  assertNumber('memberSales', memberSales, 0);
  if (grossMargin === 0) throw new RangeError('grossMargin must be above 0');
  const totalCost = rewardCost + runningCost;
  const incrementalSales = totalCost / grossMargin;
  return {
    totalCost,
    incrementalSales,
    upliftNeeded: memberSales === 0 ? 0 : incrementalSales / memberSales,
  };
}

/** Expected cost of points that are outstanding. */
function liability(outstandingPoints, costPerPoint, expectedRedemptionRate) {
  assertNumber('outstandingPoints', outstandingPoints, 0);
  assertNumber('costPerPoint', costPerPoint, 0);
  assertNumber('expectedRedemptionRate', expectedRedemptionRate, 0, 1);
  return outstandingPoints * costPerPoint * expectedRedemptionRate;
}

/** Visits a member needs before the first reward. */
function visitsToFirstReward(rewardPoints, earnRate, averageSpend) {
  assertNumber('rewardPoints', rewardPoints, 0);
  assertNumber('earnRate', earnRate, 0);
  assertNumber('averageSpend', averageSpend, 0);
  const perVisit = earnRate * averageSpend;
  if (perVisit === 0) throw new RangeError('earnRate and averageSpend must be above 0');
  return Math.ceil(rewardPoints / perVisit - 1e-9);
}

/** Net position of each coalition partner for one settlement cycle. */
function settle(partners, issuePrice, reimbursement) {
  assertNumber('issuePrice', issuePrice, 0);
  assertNumber('reimbursement', reimbursement, 0);
  const round = (n) => Math.round(n * 100) / 100;
  const lines = partners.map((p) => {
    assertNumber('issued', p.issued, 0);
    assertNumber('redeemed', p.redeemed, 0);
    const owes = round(p.issued * issuePrice);
    const owed = round(p.redeemed * reimbursement);
    return { name: p.name, owes, owed, net: round(owes - owed) };
  });
  const operatorReceives = round(lines.reduce((sum, l) => sum + l.net, 0));
  return { lines, operatorReceives };
}

module.exports = {
  rewardRate,
  programmeCost,
  breakEvenUplift,
  liability,
  visitsToFirstReward,
  settle,
};
