/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./templates/**/*.html",
    "./web/**/*.html",
    "./static/js/**/*.js",
    "./backend/**/*.py",
  ],
  theme: {
    extend: {
      colors: {
        brand: {
          navy: "#0E4D47",
          primary: "#0E4D47",
          "primary-dark": "#093935",
          "primary-light": "#16655E",
          gold: "#8C6A1F",
          "gold-light": "#A8822E",
          rust: "#B4552B",
          "rust-dark": "#974420",
        },
        surface: {
          bg: "#F7F7F4",
          white: "#FFFFFF",
          subtle: "#EFEFE9",
          border: "#E6E9E5",
        },
        ink: {
          primary: "#182421",
          secondary: "#727B77",
          muted: "#959E9A",
        },
      },
      fontFamily: {
        sans: ['"Plus Jakarta Sans"', "Inter", "system-ui", "-apple-system", "sans-serif"],
        display: ['"Plus Jakarta Sans"', "Inter", "system-ui", "sans-serif"],
      },
      boxShadow: {
        subtle: "0 1px 2px rgba(24, 36, 33, 0.04), 0 4px 12px rgba(24, 36, 33, 0.04)",
        card: "0 1px 3px rgba(24, 36, 33, 0.05), 0 10px 24px -8px rgba(24, 36, 33, 0.07)",
        elevated: "0 8px 28px -6px rgba(14, 77, 71, 0.12), 0 2px 6px rgba(24, 36, 33, 0.05)",
      },
      borderRadius: {
        sm: "4px",
        DEFAULT: "6px",
        md: "8px",
        lg: "10px",
        xl: "12px",
      },
    },
  },
  plugins: [],
};
