import "server-only";

import { createClient } from "@/lib/supabase/server";

export type ClassroomAccess = {
  userId: string | null;
  email: string | null;
  paid: boolean;
};

export async function getClassroomAccess(): Promise<ClassroomAccess> {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();

  if (!user) {
    return { userId: null, email: null, paid: false };
  }

  const { data, error } = await supabase.rpc("is_paid", { uid: user.id });
  if (error) {
    console.error("is_paid rpc failed", error.message);
    return { userId: user.id, email: user.email ?? null, paid: false };
  }

  return {
    userId: user.id,
    email: user.email ?? null,
    paid: Boolean(data),
  };
}
