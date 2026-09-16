import type { NextConfig } from "next";
import createNextIntlPlugin from "next-intl/plugin";

const withNextIntl = createNextIntlPlugin("./src/i18n/request.ts");

const nextConfig: NextConfig = {
  // Phone / LAN testing against Network URL (npm run dev)
  allowedDevOrigins: ["192.168.0.118"],
};

export default withNextIntl(nextConfig);
