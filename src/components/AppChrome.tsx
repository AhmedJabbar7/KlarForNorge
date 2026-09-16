"use client";

import { usePathname } from "@/i18n/navigation";
import { SiteHeader } from "./SiteHeader";
import { SiteFooter } from "./SiteFooter";
import { ClassroomHeader } from "./ClassroomHeader";

export function AppChrome({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  const isClassroom = pathname === "/classroom" || pathname.startsWith("/classroom/");
  const isTry = pathname === "/try" || pathname.startsWith("/try/");
  const isAuth =
    pathname === "/login" ||
    pathname === "/signup" ||
    pathname === "/forgot-password" ||
    pathname === "/reset-password" ||
    pathname.startsWith("/billing/");

  if (isClassroom) {
    return (
      <>
        <ClassroomHeader />
        <main className="flex flex-1 flex-col">{children}</main>
      </>
    );
  }

  return (
    <>
      {!isTry && <SiteHeader />}
      <main className="flex flex-1 flex-col">{children}</main>
      {!isTry && !isAuth && <SiteFooter />}
    </>
  );
}
