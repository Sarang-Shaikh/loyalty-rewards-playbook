'use strict';

const assert = require('assert');
const lib = require('./index.js');

const close = (a, b) => assert.ok(Math.abs(a - b) < 1e-6, a + ' is not close to ' + b);
let passed = 0;
const test = (name, fn) => { fn(); passed += 1; console.log('ok ' + passed + ' - ' + name); };

test('reward rate is earn rate x point value', () => {
  close(lib.rewardRate(1, 0.01), 0.01);
});

test('programme cost matches chapter 2', () => {
  const r = lib.programmeCost({ members: 10000, spendPerMember: 600, earnRate: 1, costPerPoint: 0.01, redemptionRate: 0.8 });
  close(r.memberSales, 6000000);
  close(r.pointsIssued, 6000000);
  close(r.rewardCost, 48000);
  close(r.costShareOfSales, 0.008);
});

test('break-even uplift matches chapter 2', () => {
  const r = lib.breakEvenUplift({ rewardCost: 48000, runningCost: 24000, grossMargin: 0.3, memberSales: 6000000 });
  close(r.totalCost, 72000);
  close(r.incrementalSales, 240000);
  close(r.upliftNeeded, 0.04);
});

test('liability matches chapter 2', () => {
  close(lib.liability(2500000, 0.01, 0.8), 20000);
});

test('visits to first reward matches the programme brief', () => {
  assert.strictEqual(lib.visitsToFirstReward(60, 1, 12), 5);
  assert.strictEqual(lib.visitsToFirstReward(61, 1, 12), 6);
});

test('settlement matches chapter 7', () => {
  const r = lib.settle([
    { name: 'A', issued: 400000, redeemed: 150000 },
    { name: 'B', issued: 250000, redeemed: 300000 },
    { name: 'C', issued: 50000, redeemed: 100000 },
  ], 0.012, 0.010);
  assert.deepStrictEqual(r.lines.map((l) => l.net), [3300, 0, -400]);
  assert.strictEqual(r.operatorReceives, 2900);
});

test('bad input is rejected', () => {
  assert.throws(() => lib.rewardRate('1', 0.01), TypeError);
  assert.throws(() => lib.liability(100, 0.01, 1.2), RangeError);
  assert.throws(() => lib.breakEvenUplift({ rewardCost: 1, runningCost: 1, grossMargin: 0, memberSales: 1 }), RangeError);
});

console.log(passed + ' tests passed');
