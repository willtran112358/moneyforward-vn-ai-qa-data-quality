import test from "node:test";
import assert from "node:assert/strict";
import { runApiSuite, type ApiCase, type FetchLike } from "../src/automation/api_test_runner.ts";

test("runApiSuite passes with mock fetch", async () => {
  const cases: ApiCase[] = [
    {
      id: "expense-categorize-ok",
      method: "POST",
      path: "/v1/ai/expense/categorize",
      body: { receipt_text: "JR East" },
      expectStatus: 200,
      expectBodyIncludes: ["Transportation"],
      maxLatencyMs: 2500,
    },
  ];

  const fetchMock: FetchLike = async () => ({
    status: 200,
    text: async () => JSON.stringify({ category: "Transportation", account: "625" }),
  });

  const report = await runApiSuite("https://api.example.local", cases, fetchMock);
  assert.equal(report.passed, true);
  assert.equal(report.results[0].passed, true);
});

test("runApiSuite fails on status mismatch", async () => {
  const cases: ApiCase[] = [
    {
      id: "bad",
      method: "GET",
      path: "/v1/health",
      expectStatus: 200,
      maxLatencyMs: 500,
    },
  ];
  const fetchMock: FetchLike = async () => ({
    status: 500,
    text: async () => "error",
  });
  const report = await runApiSuite("https://api.example.local", cases, fetchMock);
  assert.equal(report.passed, false);
});
