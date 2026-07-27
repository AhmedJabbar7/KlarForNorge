type VikingMascotProps = {
  className?: string;
  size?: number;
  decorative?: boolean;
};

export function VikingMascot({
  className = "",
  size = 200,
  decorative = true,
}: VikingMascotProps) {
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 200 200"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      className={className}
      role={decorative ? "img" : undefined}
      aria-hidden={decorative ? true : undefined}
      aria-label={decorative ? undefined : "KlarForNorge viking mascot"}
    >
      {/* Soft ground shadow */}
      <ellipse cx="100" cy="178" rx="48" ry="10" fill="hsl(223 40% 12% / 0.08)" />

      {/* Body */}
      <path
        d="M62 118c0-8 10-18 38-18s38 10 38 18v28c0 14-16 26-38 26s-38-12-38-26v-28z"
        fill="hsl(223 82% 34%)"
      />
      {/* Belt */}
      <rect x="68" y="138" width="64" height="10" rx="3" fill="hsl(347 90% 55%)" />
      <circle cx="100" cy="143" r="4" fill="hsl(45 90% 55%)" />

      {/* Arms */}
      <ellipse cx="54" cy="132" rx="12" ry="16" fill="hsl(223 82% 34%)" />
      <ellipse cx="146" cy="132" rx="12" ry="16" fill="hsl(223 82% 34%)" />
      <circle cx="54" cy="146" r="9" fill="hsl(28 70% 78%)" />
      <circle cx="146" cy="146" r="9" fill="hsl(28 70% 78%)" />

      {/* Head */}
      <circle cx="100" cy="88" r="42" fill="hsl(28 70% 78%)" />

      {/* Helmet */}
      <path
        d="M58 88c0-28 18-48 42-48s42 20 42 48c0 4-4 6-8 6H66c-4 0-8-2-8-6z"
        fill="hsl(223 82% 34%)"
      />
      <path
        d="M58 86h84"
        stroke="hsl(347 90% 55%)"
        strokeWidth="6"
        strokeLinecap="round"
      />
      {/* Horns */}
      <path
        d="M62 62c-14-18-8-34 2-38 6 8 8 20 4 32"
        fill="hsl(0 0% 98%)"
        stroke="hsl(223 82% 26%)"
        strokeWidth="3"
        strokeLinejoin="round"
      />
      <path
        d="M138 62c14-18 8-34-2-38-6 8-8 20-4 32"
        fill="hsl(0 0% 98%)"
        stroke="hsl(223 82% 26%)"
        strokeWidth="3"
        strokeLinejoin="round"
      />
      {/* Helmet shine */}
      <path
        d="M78 58c8-10 22-14 34-10"
        stroke="white"
        strokeWidth="4"
        strokeLinecap="round"
        opacity="0.35"
      />

      {/* Blush */}
      <ellipse cx="72" cy="98" rx="8" ry="5" fill="hsl(347 90% 70% / 0.45)" />
      <ellipse cx="128" cy="98" rx="8" ry="5" fill="hsl(347 90% 70% / 0.45)" />

      {/* Eyes */}
      <circle cx="86" cy="90" r="5" fill="hsl(223 40% 12%)" />
      <circle cx="114" cy="90" r="5" fill="hsl(223 40% 12%)" />
      <circle cx="87.5" cy="88.5" r="1.6" fill="white" />
      <circle cx="115.5" cy="88.5" r="1.6" fill="white" />

      {/* Smile */}
      <path
        d="M88 108c6 8 18 8 24 0"
        stroke="hsl(223 40% 12%)"
        strokeWidth="3.5"
        strokeLinecap="round"
      />

      {/* Beard tuft */}
      <path
        d="M92 118c4 8 12 8 16 0"
        fill="hsl(30 40% 55%)"
        opacity="0.85"
      />
    </svg>
  );
}
