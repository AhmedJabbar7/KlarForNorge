"use client";

import { useCallback, useEffect, useState } from "react";
import type { ExamId } from "@/lib/content";
import { createClient } from "@/lib/supabase/client";

export type TopicStatus = "not_started" | "in_progress" | "done";

export type TopicProgress = Record<string, TopicStatus>;

export type PracticeTopicStats = {
  answered: number;
  correct: number;
};

export type PracticeProgress = Record<string, PracticeTopicStats>;

export type ExamAttempt = {
  mockId: string;
  score: number;
  correctCount: number;
  totalQuestions: number;
  completedAt: string;
  answers?: Record<string, string>;
};

function notify(name: string) {
  if (typeof window === "undefined") return;
  window.dispatchEvent(new Event(name));
}

async function requireUserId() {
  const supabase = createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  return user?.id ?? null;
}

export async function logout() {
  const supabase = createClient();
  await supabase.auth.signOut();
  notify("kfn-auth-change");
  notify("kfn-paid-change");
  notify("kfn-progress-change");
  notify("kfn-exam-change");
}

export function useCurrentUser() {
  const [user, setUser] = useState<string | null>(null);
  const [ready, setReady] = useState(false);

  useEffect(() => {
    const supabase = createClient();

    async function sync() {
      const {
        data: { user: authUser },
      } = await supabase.auth.getUser();
      if (!authUser) {
        setUser(null);
        setReady(true);
        return;
      }

      const { data: profile } = await supabase
        .from("profiles")
        .select("display_name")
        .eq("id", authUser.id)
        .maybeSingle();

      setUser(
        profile?.display_name ||
          authUser.email ||
          authUser.id,
      );
      setReady(true);
    }

    void sync();

    const {
      data: { subscription },
    } = supabase.auth.onAuthStateChange(() => {
      void sync();
      notify("kfn-auth-change");
      notify("kfn-paid-change");
      notify("kfn-progress-change");
      notify("kfn-exam-change");
    });

    window.addEventListener("kfn-auth-change", sync);
    return () => {
      subscription.unsubscribe();
      window.removeEventListener("kfn-auth-change", sync);
    };
  }, []);

  return { user, ready };
}

export function useIsPaid() {
  const [paid, setPaid] = useState(false);
  const [ready, setReady] = useState(false);

  useEffect(() => {
    const supabase = createClient();

    async function sync() {
      const {
        data: { user },
      } = await supabase.auth.getUser();
      if (!user) {
        setPaid(false);
        setReady(true);
        return;
      }

      const { data, error } = await supabase.rpc("is_paid", { uid: user.id });
      if (error) {
        console.error("is_paid failed", error.message);
        setPaid(false);
      } else {
        setPaid(Boolean(data));
      }
      setReady(true);
    }

    void sync();
    window.addEventListener("kfn-paid-change", sync);
    window.addEventListener("kfn-auth-change", sync);

    const {
      data: { subscription },
    } = supabase.auth.onAuthStateChange(() => {
      void sync();
    });

    return () => {
      subscription.unsubscribe();
      window.removeEventListener("kfn-paid-change", sync);
      window.removeEventListener("kfn-auth-change", sync);
    };
  }, []);

  const unlock = useCallback(() => {
    // Stripe will grant entitlements later; keep API for callers.
    notify("kfn-paid-change");
  }, []);

  return { paid, ready, unlock };
}

export function useClassroomExam() {
  const [exam, setExam] = useState<ExamId>("social-studies");
  const [ready, setReady] = useState(false);

  useEffect(() => {
    const supabase = createClient();

    async function sync() {
      const {
        data: { user },
      } = await supabase.auth.getUser();
      if (!user) {
        setExam("social-studies");
        setReady(true);
        return;
      }

      const { data } = await supabase
        .from("profiles")
        .select("exam_id")
        .eq("id", user.id)
        .maybeSingle();

      setExam(data?.exam_id === "citizenship" ? "citizenship" : "social-studies");
      setReady(true);
    }

    void sync();
    window.addEventListener("kfn-exam-change", sync);
    window.addEventListener("kfn-auth-change", sync);

    return () => {
      window.removeEventListener("kfn-exam-change", sync);
      window.removeEventListener("kfn-auth-change", sync);
    };
  }, []);

  const update = useCallback(async (next: ExamId) => {
    setExam(next);
    const supabase = createClient();
    const {
      data: { user },
    } = await supabase.auth.getUser();
    if (!user) return;

    await supabase
      .from("profiles")
      .update({ exam_id: next })
      .eq("id", user.id);

    notify("kfn-exam-change");
  }, []);

  return { exam, ready, setExam: update };
}

export async function setTopicStatus(topicId: string, status: TopicStatus) {
  const userId = await requireUserId();
  if (!userId) return;

  const supabase = createClient();
  const { error } = await supabase.from("topic_progress").upsert(
    {
      user_id: userId,
      topic_id: topicId,
      status,
      updated_at: new Date().toISOString(),
    },
    { onConflict: "user_id,topic_id" },
  );

  if (error) {
    console.error("setTopicStatus failed", error.message);
    return;
  }
  notify("kfn-progress-change");
}

export async function recordPracticeAnswer(topicId: string, correct: boolean) {
  const userId = await requireUserId();
  if (!userId) return;

  const supabase = createClient();
  const { data: existing } = await supabase
    .from("practice_stats")
    .select("answered, correct")
    .eq("user_id", userId)
    .eq("topic_id", topicId)
    .maybeSingle();

  const answered = (existing?.answered ?? 0) + 1;
  const correctCount = (existing?.correct ?? 0) + (correct ? 1 : 0);

  const { error } = await supabase.from("practice_stats").upsert(
    {
      user_id: userId,
      topic_id: topicId,
      answered,
      correct: correctCount,
      updated_at: new Date().toISOString(),
    },
    { onConflict: "user_id,topic_id" },
  );

  if (error) {
    console.error("recordPracticeAnswer failed", error.message);
    return;
  }
  notify("kfn-progress-change");
}

export async function recordExamAttempt(attempt: ExamAttempt) {
  const userId = await requireUserId();
  if (!userId) return;

  const supabase = createClient();
  const { error } = await supabase.from("mock_attempts").insert({
    user_id: userId,
    mock_id: attempt.mockId,
    score: attempt.score,
    correct_count: attempt.correctCount,
    total_questions: attempt.totalQuestions,
    answers: attempt.answers ?? {},
    completed_at: attempt.completedAt,
  });

  if (error) {
    console.error("recordExamAttempt failed", error.message);
    return;
  }
  notify("kfn-progress-change");
}

export function useProgress() {
  const [topics, setTopics] = useState<TopicProgress>({});
  const [practice, setPractice] = useState<PracticeProgress>({});
  const [attempts, setAttempts] = useState<ExamAttempt[]>([]);

  useEffect(() => {
    const supabase = createClient();

    async function sync() {
      const {
        data: { user },
      } = await supabase.auth.getUser();
      if (!user) {
        setTopics({});
        setPractice({});
        setAttempts([]);
        return;
      }

      const [topicRes, practiceRes, attemptRes] = await Promise.all([
        supabase
          .from("topic_progress")
          .select("topic_id, status")
          .eq("user_id", user.id),
        supabase
          .from("practice_stats")
          .select("topic_id, answered, correct")
          .eq("user_id", user.id),
        supabase
          .from("mock_attempts")
          .select(
            "mock_id, score, correct_count, total_questions, completed_at, answers",
          )
          .eq("user_id", user.id)
          .order("completed_at", { ascending: false })
          .limit(50),
      ]);

      const topicMap: TopicProgress = {};
      for (const row of topicRes.data ?? []) {
        topicMap[row.topic_id] = row.status;
      }
      setTopics(topicMap);

      const practiceMap: PracticeProgress = {};
      for (const row of practiceRes.data ?? []) {
        practiceMap[row.topic_id] = {
          answered: row.answered,
          correct: row.correct,
        };
      }
      setPractice(practiceMap);

      setAttempts(
        (attemptRes.data ?? []).map((row) => ({
          mockId: row.mock_id,
          score: row.score,
          correctCount: row.correct_count,
          totalQuestions: row.total_questions,
          completedAt: row.completed_at,
          answers:
            row.answers && typeof row.answers === "object"
              ? (row.answers as Record<string, string>)
              : undefined,
        })),
      );
    }

    void sync();
    window.addEventListener("kfn-progress-change", sync);
    window.addEventListener("kfn-auth-change", sync);

    return () => {
      window.removeEventListener("kfn-progress-change", sync);
      window.removeEventListener("kfn-auth-change", sync);
    };
  }, []);

  return { topics, practice, attempts };
}
