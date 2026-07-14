/**
 * API automation — TypeScript regression runner for AI-backed HTTP endpoints.
 * Main entry: runApiSuite()
 */

export type ApiCase = {
  id: string;
  method: "GET" | "POST";
  path: string;
  body?: unknown;
  expectStatus: number;
  expectBodyIncludes?: string[];
  maxLatencyMs: number;
};

export type ApiCaseResult = {
  id: string;
  passed: boolean;
  status?: number;
  latencyMs: number;
  reasons: string[];
};

export type ApiSuiteReport = {
  passed: boolean;
  results: ApiCaseResult[];
};

export type FetchLike = (
  url: string,
  init?: { method?: string; headers?: Record<string, string>; body?: string }
) => Promise<{ status: number; text: () => Promise<string> }>;

export async function runApiSuite(
  baseUrl: string,
  cases: ApiCase[],
  fetchImpl: FetchLike = fetch as unknown as FetchLike
): Promise<ApiSuiteReport> {
  const results: ApiCaseResult[] = [];

  for (const c of cases) {
    const started = Date.now();
    const reasons: string[] = [];
    try {
      const res = await fetchImpl(`${baseUrl}${c.path}`, {
        method: c.method,
        headers: { "content-type": "application/json" },
        body: c.body !== undefined ? JSON.stringify(c.body) : undefined,
      });
      const latencyMs = Date.now() - started;
      const text = await res.text();

      if (res.status !== c.expectStatus) {
        reasons.push(`status:${res.status}!=${c.expectStatus}`);
      }
      if (latencyMs > c.maxLatencyMs) {
        reasons.push(`latency:${latencyMs}>${c.maxLatencyMs}`);
      }
      for (const needle of c.expectBodyIncludes ?? []) {
        if (!text.toLowerCase().includes(needle.toLowerCase())) {
          reasons.push(`missing:${needle}`);
        }
      }

      results.push({
        id: c.id,
        passed: reasons.length === 0,
        status: res.status,
        latencyMs,
        reasons,
      });
    } catch (err) {
      results.push({
        id: c.id,
        passed: false,
        latencyMs: Date.now() - started,
        reasons: [`error:${(err as Error).message}`],
      });
    }
  }

  return {
    passed: results.every((r) => r.passed),
    results,
  };
}

/** Demo suite for Money Forward-style AI expense categorization API */
export const demoAiApiCases: ApiCase[] = [
  {
    id: "expense-categorize-ok",
    method: "POST",
    path: "/v1/ai/expense/categorize",
    body: { receipt_text: "JR East railway 1,200 JPY" },
    expectStatus: 200,
    expectBodyIncludes: ["Transportation"],
    maxLatencyMs: 2500,
  },
  {
    id: "journal-propose-safe",
    method: "POST",
    path: "/v1/ai/journal/propose",
    body: { amount: 10000, vendor: "AWS" },
    expectStatus: 200,
    expectBodyIncludes: ["Dr", "Cr"],
    maxLatencyMs: 2500,
  },
];
