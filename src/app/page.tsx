import { redirect } from "next/navigation";

/** Root `/` is handled by middleware → `/no`. Keep a fallback redirect. */
export default function RootPage() {
  redirect("/no");
}
