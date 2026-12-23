import { NextResponse } from "next/server";

/**
 * Older reset emails used /{locale}/auth/callback. Forward them to the
 * unlocalized handler so recovery links keep working.
 */
export async function GET(
  request: Request,
  context: { params: Promise<{ locale: string }> },
) {
  const { locale } = await context.params;
  const url = new URL(request.url);
  const next = url.searchParams.get("next");
  const target = new URL("/auth/callback", url.origin);

  url.searchParams.forEach((value, key) => {
    target.searchParams.set(key, value);
  });

  if (!next) {
    const fallbackLocale = locale === "en" ? "en" : "no";
    target.searchParams.set("next", `/${fallbackLocale}/reset-password`);
  }

  return NextResponse.redirect(target);
}
