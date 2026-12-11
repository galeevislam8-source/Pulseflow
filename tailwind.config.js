/** @type {import('tailwindcss').Config} */
module.exports = {
  darkMode: "class",
  content: ["./www/index.html", "./templates/index.html"],
  theme: {
    extend: {
      fontFamily: {
        sans: ['"Inter Variable"', "Inter", "ui-sans-serif", "system-ui", "sans-serif"],
        mono: [
          '"JetBrains Mono Variable"',
          "JetBrains Mono",
          "ui-monospace",
          "SFMono-Regular",
          "Menlo",
          "monospace",
        ],
      },
      colors: {
        ink: "#000000",
        panel: "#121214",
      },
      borderRadius: {
        "4xl": "2rem",
      },
      opacity: {
        55: "0.55",
      },
      boxShadow: {
        bento:
          "inset 0 1px 0 rgba(255,255,255,0.04), 0 30px 80px -60px rgba(0,0,0,1)",
        "white-glow": "0 10px 40px -12px rgba(255,255,255,0.35)",
      },
      keyframes: {
        "fade-in": {
          "0%": { opacity: "0", transform: "translateY(8px)" },
          "100%": { opacity: "1", transform: "translateY(0)" },
        },
        "modal-in": {
          "0%": { opacity: "0", transform: "translateY(14px) scale(0.98)" },
          "100%": { opacity: "1", transform: "translateY(0) scale(1)" },
        },
        "toast-in": {
          "0%": { opacity: "0", transform: "translateY(10px)" },
          "100%": { opacity: "1", transform: "translateY(0)" },
        },
        "flame-pulse": {
          "0%, 100%": { transform: "scale(1)", opacity: "0.92" },
          "50%": { transform: "scale(1.12)", opacity: "1" },
        },
      },
      animation: {
        "fade-in": "fade-in 0.35s ease-out both",
        "modal-in": "modal-in 0.25s ease-out both",
        "toast-in": "toast-in 0.25s ease-out both",
      },
    },
  },
  plugins: [],
};
