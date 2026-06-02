import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}", "./lib/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#17211f",
        mist: "#eef4f1",
        sea: "#1d6f64",
        coral: "#c9583b"
      }
    }
  },
  plugins: []
};

export default config;
