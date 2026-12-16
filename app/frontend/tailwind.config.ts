import type { Config } from "tailwindcss";
import animate from "tailwindcss-animate";

const token = (name: string) => `hsl(var(--${name}) / <alpha-value>)`;

export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        background: token("background"),
        foreground: token("foreground"),
        night: token("night"),
        "on-night": token("on-night"),
        "muted-on-night": token("muted-on-night"),
        card: { DEFAULT: token("card"), foreground: token("card-foreground") },
        primary: { DEFAULT: token("primary"), foreground: token("primary-foreground") },
        secondary: { DEFAULT: token("secondary"), foreground: token("secondary-foreground") },
        brand: token("brand"),
        muted: { foreground: token("muted-foreground") },
        destructive: { DEFAULT: token("destructive"), soft: token("destructive-soft") },
        warning: { DEFAULT: token("warning"), soft: token("warning-soft") },
        border: token("border"),
        input: token("input"),
        ring: token("ring"),
        glow: token("glow"),
        coral: token("coral"),
        "yellow-bell": token("yellow-bell"),
      },
      borderRadius: { lg: "var(--radius)", md: "6px" },
      fontFamily: {
        sans: ["system-ui", "-apple-system", "Segoe UI", "Roboto", "Helvetica Neue", "Arial", "sans-serif"],
        serif: ["Georgia", "Cambria", "Times New Roman", "Times", "serif"],
      },
      boxShadow: {
        sm: "0 1px 0 #13233d0f, 0 6px 18px -10px #13233d59",
        lg: "0 1px 0 #13233d0f, 0 18px 40px -16px #13233d99",
        glow: "0 0 0 3px hsl(var(--glow))",
      },
    },
  },
  plugins: [animate],
} satisfies Config;
