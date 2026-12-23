import { LegalDocPage, legalMetadata } from "@/lib/legal-page";

export const generateMetadata = legalMetadata("terms");
export default LegalDocPage({ id: "terms" });
