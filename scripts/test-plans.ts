/**
 * Offline verification of plan pricing + access_until math (no Stripe/network).
 * Usage: npm run test:plans
 */

import assert from "node:assert/strict";
import {
  computeAccessUntil,
  isPaidPlanId,
  planPriceNok,
} from "../src/lib/plans";
import {
  EXAM_PACKAGE_PRICE,
  PLAN_10_DAYS_PRICE,
  PLAN_30_DAYS_PRICE,
  toIsoDate,
  addDays,
} from "../src/lib/pricing";

const today = new Date(2026, 8, 16); // 16 Sep 2026 local

assert.equal(planPriceNok("days_10"), PLAN_10_DAYS_PRICE);
assert.equal(planPriceNok("days_30"), PLAN_30_DAYS_PRICE);
assert.equal(planPriceNok("exam_package"), EXAM_PACKAGE_PRICE);
assert.ok(isPaidPlanId("days_10"));
assert.ok(!isPaidPlanId("monthly"));

const end10 = computeAccessUntil("days_10", null, today);
assert.equal(toIsoDate(end10), toIsoDate(addDays(today, 10)));
assert.equal(end10.getHours(), 23);

const end30 = computeAccessUntil("days_30", null, today);
assert.equal(toIsoDate(end30), toIsoDate(addDays(today, 30)));

const examIso = toIsoDate(addDays(today, 20));
const endExam = computeAccessUntil("exam_package", examIso, today);
assert.equal(toIsoDate(endExam), examIso);

assert.throws(() => computeAccessUntil("exam_package", null, today));
assert.throws(() => computeAccessUntil("exam_package", "not-a-date", today));

console.log("test:plans OK");
