/**
 * Runs Stripe CLI even when Cursor's terminal has a stale PATH.
 * Usage: npm run stripe:listen
 */

import { spawn } from "node:child_process";
import { existsSync } from "node:fs";
import { join } from "node:path";

function findStripe() {
  const fromEnv = process.env.STRIPE_CLI_PATH?.trim();
  if (fromEnv && existsSync(fromEnv)) return fromEnv;

  const localAppData = process.env.LOCALAPPDATA || "";
  const wingetLink = join(
    localAppData,
    "Microsoft",
    "WinGet",
    "Links",
    "stripe.exe",
  );
  if (existsSync(wingetLink)) return wingetLink;

  return "stripe";
}

const stripeBin = findStripe();
const args = ["listen", "--forward-to", "localhost:3000/api/stripe/webhook"];

console.log(`Using: ${stripeBin}`);
console.log(`Args:  stripe ${args.join(" ")}\n`);
console.log(
  "Copy the whsec_… into .env.local as STRIPE_WEBHOOK_SECRET, then restart npm run dev.\n",
);

const child = spawn(stripeBin, args, {
  stdio: "inherit",
  shell: process.platform === "win32",
});

child.on("error", (err) => {
  console.error(err.message);
  console.error("\nStripe CLI not found. Install: winget install Stripe.StripeCli");
  console.error(
    "Then fully quit and reopen Cursor (PATH refresh), or set STRIPE_CLI_PATH.",
  );
  process.exit(1);
});

child.on("exit", (code) => process.exit(code ?? 1));
