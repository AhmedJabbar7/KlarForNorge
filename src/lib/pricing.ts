export const PLAN_10_DAYS_PRICE = 269;
export const PLAN_30_DAYS_PRICE = 389;
export const EXAM_PACKAGE_PRICE = 499;
export const MAX_EXAM_DAYS = 100;

export function formatKr(amount: number): string {
  return `${amount} kr`;
}

/** Inclusive day count from today (local) to exam date (YYYY-MM-DD). */
export function daysUntilExam(examDateIso: string, today = new Date()): number | null {
  if (!examDateIso) return null;
  const [y, m, d] = examDateIso.split("-").map(Number);
  if (!y || !m || !d) return null;
  const exam = new Date(y, m - 1, d);
  const start = new Date(today.getFullYear(), today.getMonth(), today.getDate());
  const diffMs = exam.getTime() - start.getTime();
  const days = Math.round(diffMs / (1000 * 60 * 60 * 24)) + 1;
  return days;
}

export function isValidExamDate(examDateIso: string, today = new Date()): boolean {
  const days = daysUntilExam(examDateIso, today);
  if (days === null) return false;
  return days >= 1 && days <= MAX_EXAM_DAYS;
}

export function toIsoDate(date: Date): string {
  const y = date.getFullYear();
  const m = String(date.getMonth() + 1).padStart(2, "0");
  const d = String(date.getDate()).padStart(2, "0");
  return `${y}-${m}-${d}`;
}

export function addDays(date: Date, days: number): Date {
  const next = new Date(date.getFullYear(), date.getMonth(), date.getDate());
  next.setDate(next.getDate() + days);
  return next;
}
