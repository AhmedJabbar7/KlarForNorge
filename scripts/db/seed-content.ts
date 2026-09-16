/**
 * Upsert topics, questions, and mocks from content/*.json into Supabase.
 *
 * Requires SUPABASE_SERVICE_ROLE_KEY + NEXT_PUBLIC_SUPABASE_URL in .env.local
 * (or the environment). Never run this with the anon key — RLS blocks writes.
 *
 * Usage: npm run db:seed
 */

import { createClient, type SupabaseClient } from "@supabase/supabase-js";
import { config as loadEnv } from "dotenv";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";

loadEnv({ path: resolve(process.cwd(), ".env.local") });
loadEnv(); // fallback .env

const ROOT = resolve(process.cwd());
const BATCH = 150;

type Localized = { no: string; en?: string };

type TopicRow = {
  id: string;
  categoryId: string;
  title: Localized;
  summary: Localized;
  bodyMarkdown: Localized;
  officialUrl: string;
  sources: { label: string; url: string }[];
  lastVerified: string;
};

type QuestionRow = {
  id: string;
  topicId: string;
  stem: Localized;
  options: { id: string; text: Localized }[];
  correctOptionId: string;
  explanation: Localized;
};

type MockRow = {
  id: string;
  exam: string;
  title: Localized;
  isDemo: boolean;
  durationMinutes: number;
  passingScore: number;
  questionIds: string[];
};

function readJson<T>(rel: string): T {
  const path = resolve(ROOT, rel);
  return JSON.parse(readFileSync(path, "utf8")) as T;
}

function requireEnv(name: string): string {
  const value = process.env[name]?.trim();
  if (!value) {
    throw new Error(`Missing ${name}. Copy .env.example to .env.local and fill Supabase keys.`);
  }
  if (/PASTE_|your_/i.test(value)) {
    throw new Error(
      `${name} still has a placeholder. Paste the real key from Supabase → Settings → API Keys, then save .env.local (Ctrl+S).`,
    );
  }
  if (name.includes("KEY") && value.length < 40) {
    throw new Error(
      `${name} looks too short (${value.length} chars). Real keys are long (often 200+). Check you copied the full key.`,
    );
  }
  return value;
}

async function upsertBatches(
  client: SupabaseClient,
  table: string,
  rows: Record<string, unknown>[],
  onConflict: string,
) {
  for (let i = 0; i < rows.length; i += BATCH) {
    const chunk = rows.slice(i, i + BATCH);
    const { error } = await client.from(table).upsert(chunk as never, { onConflict });
    if (error) {
      throw new Error(`${table} upsert failed at offset ${i}: ${error.message}`);
    }
    console.log(`  ${table}: ${Math.min(i + BATCH, rows.length)} / ${rows.length}`);
  }
}

async function assertSupabaseReachable(url: string) {
  const healthUrl = `${url.replace(/\/$/, "")}/rest/v1/`;
  try {
    const res = await fetch(healthUrl, { method: "HEAD" });
    if (res.status >= 500) {
      throw new Error(`HTTP ${res.status}`);
    }
  } catch (err) {
    const host = (() => {
      try {
        return new URL(url).hostname;
      } catch {
        return url;
      }
    })();
    const hint =
      err instanceof Error && /fetch failed|ENOTFOUND|getaddrinfo/i.test(err.message)
        ? `Cannot reach ${host}. Copy Project URL exactly from Supabase → Settings → API Keys (top of page) into NEXT_PUBLIC_SUPABASE_URL. It must match the project where you copied the keys.`
        : err instanceof Error
          ? err.message
          : String(err);
    throw new Error(`Supabase connection failed: ${hint}`);
  }
}

async function main() {
  const url = requireEnv("NEXT_PUBLIC_SUPABASE_URL");
  const serviceKey = requireEnv("SUPABASE_SERVICE_ROLE_KEY");

  if (!url.startsWith("https://") || !url.includes(".supabase.co")) {
    throw new Error(
      "NEXT_PUBLIC_SUPABASE_URL must look like https://YOUR_REF.supabase.co — copy it from Supabase dashboard.",
    );
  }

  await assertSupabaseReachable(url);

  const supabase = createClient(url, serviceKey, {
    auth: { persistSession: false, autoRefreshToken: false },
  });

  const topics = readJson<TopicRow[]>("content/topics.json");
  const questions = readJson<QuestionRow[]>("content/questions.json");
  const mocks = readJson<MockRow[]>("content/mocks.json");

  const topicIds = new Set(topics.map((t) => t.id));
  const questionIds = new Set(questions.map((q) => q.id));

  const orphanQuestions = questions.filter((q) => !topicIds.has(q.topicId));
  if (orphanQuestions.length) {
    throw new Error(
      `Questions reference missing topics: ${orphanQuestions
        .slice(0, 5)
        .map((q) => `${q.id}→${q.topicId}`)
        .join(", ")}`,
    );
  }

  for (const mock of mocks) {
    if (!mock.questionIds?.length) {
      throw new Error(`Mock ${mock.id} has empty questionIds`);
    }
    const missing = mock.questionIds.filter((id) => !questionIds.has(id));
    if (missing.length) {
      throw new Error(
        `Mock ${mock.id} references missing questions: ${missing.slice(0, 8).join(", ")}`,
      );
    }
  }

  console.log("Seeding topics…");
  await upsertBatches(
    supabase,
    "topics",
    topics.map((t) => ({
      id: t.id,
      category_id: t.categoryId,
      title: t.title,
      summary: t.summary,
      body_markdown: t.bodyMarkdown,
      official_url: t.officialUrl,
      sources: t.sources,
      last_verified: t.lastVerified || null,
      status: "published",
    })),
    "id",
  );

  console.log("Seeding questions…");
  await upsertBatches(
    supabase,
    "questions",
    questions.map((q) => ({
      id: q.id,
      topic_id: q.topicId,
      stem: q.stem,
      options: q.options,
      correct_option_id: q.correctOptionId,
      explanation: q.explanation,
      status: "published",
    })),
    "id",
  );

  console.log("Seeding mocks…");
  await upsertBatches(
    supabase,
    "mocks",
    mocks.map((m) => ({
      id: m.id,
      exam: m.exam,
      title: m.title,
      is_demo: m.isDemo,
      duration_minutes: m.durationMinutes,
      passing_score: m.passingScore,
      question_ids: m.questionIds,
      status: "published",
    })),
    "id",
  );

  console.log(
    `Done. topics=${topics.length} questions=${questions.length} mocks=${mocks.length}`,
  );
}

main().catch((err) => {
  console.error(err instanceof Error ? err.message : err);
  process.exit(1);
});
