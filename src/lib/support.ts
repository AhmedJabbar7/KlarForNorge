/** Optional public support address. Leave unset until a real inbox exists. */
export function getSupportEmail(): string | null {
  const value = process.env.NEXT_PUBLIC_SUPPORT_EMAIL?.trim();
  if (!value || !value.includes("@")) return null;
  return value;
}
