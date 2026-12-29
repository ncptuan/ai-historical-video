// node --test working-space/tools/timer/test_worker.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { beforeEach, test } from "node:test";
import { tick } from "./worker.js";

const env = { REPO: "o/r", WORKFLOW: "w.yml", GITHUB_TOKEN: "t", DRY_RUN: "0" };
const at = (minute) => Date.parse(`2027-01-03T17:${minute}:00Z`);
let runs, status, dispatches, queries;

beforeEach(() => {
  runs = []; status = 200; dispatches = []; queries = [];
  globalThis.fetch = async (url, init) => {
    if (status !== 200) return new Response("bad key", { status });
    if (url.endsWith("/dispatches")) {
      dispatches.push(JSON.parse(init.body));
      return new Response(null, { status: 204 });
    }
    queries.push(new URL(url).searchParams);
    return Response.json({ workflow_runs: runs });
  };
});

test("starts a real run when there is none", async () => {
  assert.equal(await tick(env, at(17)), "started");
  assert.deepEqual(dispatches, [{ ref: "main", inputs: { dry_run: "false", cron_run: "true" } }]);
  assert.equal(queries[0].get("created"), ">=2027-01-03T17:00:00Z");
});

test("does not start a second run", async () => {
  runs = [{ html_url: "u" }];
  assert.equal(await tick(env, at(32)), "already-running");
  assert.equal(dispatches.length, 0);
});

test("every later tick tries again when there is still no run", async () => {
  assert.equal(await tick(env, at(32)), "started");
  assert.equal(await tick(env, at(42)), "started");
});

test("trial mode asks for a trial run", async () => {
  await tick({ ...env, DRY_RUN: "1" }, at(17));
  assert.equal(dispatches[0].inputs.dry_run, "true");
});

test("the last tick does nothing when a run exists", async () => {
  runs = [{ html_url: "u" }];
  assert.equal(await tick(env, at(42)), "already-running");
  assert.equal(dispatches.length, 0);
});

test("a bad key fails with its status and never leaks", async () => {
  status = 401;
  await assert.rejects(tick({ ...env, GITHUB_TOKEN: "s3cret" }, at(17)), (e) => /401/.test(e.message) && !e.message.includes("s3cret"));
});

test("the schedule names Sunday (UTC), stays in one hour", () => {
  const cron = readFileSync(new URL("./wrangler.jsonc", import.meta.url), "utf8").match(/"crons": \["([^"]+)"/)[1];
  assert.equal(cron, "17,32,42 17 * * SUN");
});

test("the workflow accepts every input the worker sends and has no schedule of its own", async () => {
  await tick(env, at(17));
  const yml = readFileSync(new URL("../../../.github/workflows/stage-1-script.yml", import.meta.url), "utf8");
  for (const name of Object.keys(dispatches[0].inputs)) assert.match(yml, new RegExp(`^      ${name}:$`, "m"));
  assert.doesNotMatch(yml, /^  schedule:/m);
});
