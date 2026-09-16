import createMiddleware from "next-intl/middleware";
import { type NextRequest, NextResponse } from "next/server";
import { routing } from "./i18n/routing";
import { updateSession } from "./lib/supabase/middleware";

const handleI18n = createMiddleware(routing);

export async function middleware(request: NextRequest) {
  const { pathname } = request.nextUrl;

  // Stripe webhooks + auth code exchange must not go through i18n redirects
  if (pathname.startsWith("/api/") || pathname.startsWith("/auth/")) {
    return updateSession(request, NextResponse.next());
  }

  const response = handleI18n(request);
  return updateSession(request, response);
}

export const config = {
  matcher: [
    "/",
    "/(no|en)/:path*",
    "/((?!_next|_vercel|.*\\..*).*)",
  ],
};
