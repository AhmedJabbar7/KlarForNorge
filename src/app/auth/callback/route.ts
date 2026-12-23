import { NextResponse } from "next/server";
import { createClient } from "@/lib/supabase/server";
import { localeFromPath, safeInternalPath } from "@/lib/auth-redirect";

/**
 * Exchanges the auth code from email links (confirm / password recovery).
 * Configure this URL in Supabase Auth → URL Configuration → Redirect URLs:
 *   http://localhost:3000/auth/callback
 *   https://YOUR_DOMAIN/auth/callback
 */
export async function GET(request: Request) {
  const { searchParams, origin } = new URL(request.url);
  const code = searchParams.get("code");
  const next = safeInternalPath(searchParams.get("next"), "/");
  const locale = localeFromPath(next);

  if (code) {
    const supabase = await createClient();
    const { error } = await supabase.auth.exchangeCodeForSession(code);
    if (!error) {
      return NextResponse.redirect(`${origin}${next}`);
    }
  }

  return NextResponse.redirect(`${origin}/${locale}/login?error=auth`);
}
