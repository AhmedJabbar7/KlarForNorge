import { setRequestLocale } from "next-intl/server";
import { redirect } from "next/navigation";
import { getClassroomAccess } from "@/lib/access";
import { ClassroomPaywall } from "@/components/ClassroomPaywall";

type Props = {
  children: React.ReactNode;
  params: Promise<{ locale: string }>;
};

export default async function ClassroomLayout({ children, params }: Props) {
  const { locale } = await params;
  setRequestLocale(locale);

  const access = await getClassroomAccess();

  if (!access.userId) {
    redirect(`/${locale}/login?next=/classroom`);
  }

  if (!access.paid) {
    return <ClassroomPaywall />;
  }

  return <>{children}</>;
}
