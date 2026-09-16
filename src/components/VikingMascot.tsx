import Image from "next/image";

const MASCOT_SRC = {
  default: "/mascots/viking-mascot.png",
  welcome: "/mascots/viking-mascot-welcome.png",
} as const;

type VikingMascotProps = {
  className?: string;
  size?: number;
  decorative?: boolean;
  variant?: keyof typeof MASCOT_SRC;
};

export function VikingMascot({
  className = "",
  size = 200,
  decorative = true,
  variant = "default",
}: VikingMascotProps) {
  return (
    <Image
      src={MASCOT_SRC[variant]}
      alt={decorative ? "" : "KlarForNorge viking mascot"}
      width={size}
      height={size}
      className={className}
      role={decorative ? "presentation" : undefined}
      aria-hidden={decorative ? true : undefined}
      priority={size >= 200}
    />
  );
}
