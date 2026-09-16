/**
 * Prints Stripe setup status and next commands (no secrets).
 * Usage: npm run setup:stripe
 */

import { config as loadEnv } from "dotenv";
import { resolve } from "node:path";
import { spawnSync } from "node:child_process";

loadEnv({ path: resolve(process.cwd(), ".env.local") });
loadEnv();

function present(name: string): boolean {
  const v = process.env[name]?.trim();
  if (!v) return false;
  if (/PASTE_|your_|sk_test_\.\.\.|whsec_\.\.\./i.test(v)) return false;
  return v.length >= 8;
}

function stripeCli(): string | null {
  const r = spawnSync("stripe", ["version"], { encoding: "utf8", shell: true });
  if (r.status === 0) {
    return (r.stdout || r.stderr || "ok").trim().split("\n")[0] ?? "ok";
  }
  return null;
}

console.log("KlarForNorge — Stripe setup check\n");

const rows: [string, boolean][] = [
  ["NEXT_PUBLIC_APP_URL", present("NEXT_PUBLIC_APP_URL")],
  ["STRIPE_SECRET_KEY", present("STRIPE_SECRET_KEY")],
  ["STRIPE_WEBHOOK_SECRET", present("STRIPE_WEBHOOK_SECRET")],
  ["NEXT_PUBLIC_SUPABASE_URL", present("NEXT_PUBLIC_SUPABASE_URL")],
  ["SUPABASE_SERVICE_ROLE_KEY", present("SUPABASE_SERVICE_ROLE_KEY")],
];

for (const [name, ok] of rows) {
  console.log(`  ${ok ? "OK " : "NO "} ${name}`);
}

const cli = stripeCli();
console.log(`  ${cli ? "OK " : "NO "} Stripe CLI${cli ? ` (${cli})` : ""}`);

const ready = rows.every(([, ok]) => ok) && Boolean(cli);

console.log("\nAdd to .env.local if missing:\n");
console.log("  NEXT_PUBLIC_APP_URL=http://localhost:3000");
console.log("  STRIPE_SECRET_KEY=sk_test_...");
console.log("  STRIPE_WEBHOOK_SECRET=whsec_...  # from: stripe listen\n");

if (!cli) {
  console.log("Install Stripe CLI: https://stripe.com/docs/stripe-cli");
  console.log("  (winget install Stripe.StripeCli)\n");
}

Console.log("Then run:");
console.log("  npm run stripe:listen");
console.log("  # or: stripe listen --forward-to localhost:3000/api/stripe/webhook");
console.log("  npm run verify:paywall");
console.log("  npm run dev");
console.log("\nFull checklist: docs/STRIPE_PAYWALL.md\n");

process.exit(ready ? 0 : 2);
