export type AppLocale = "no" | "en";

/** Allow only same-origin relative paths. Blocks protocol-relative and absolute URLs. */
export function safeInternalPath(
  next: string | null | undefined,
  fallback: string,
): string {
  if (!next) return fallback;
  if (!next.startsWith("/")) return fallback;
  if (next.startsWith("//") || next.startsWith("/\\")) return fallback;
  if (next.includes("\\") || next.includes("://")) return fallback;
  return next;
}

export function localeFromPath(path: string): AppLocale {
  return path === "/en" || path.startsWith("/en/") ? "en" : "no";
}

export function authCallbackUrl(origin: string, nextPath: string): string {
  const next = safeInternalPath(nextPath, "/");
  return `${origin.replace(/\/$/, "")}/auth/callback?next=${encodeURIComponent(next)}`;
}
