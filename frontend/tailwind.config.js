/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'board-primary': '#D4A574',
        'board-secondary': '#C4956A',
        'board-line': '#8B4513',
        'piece-red': '#C41E3A',
        'piece-red-dark': '#8B0000',
        'piece-black': '#1C1C1C',
        'bg-primary': '#1A1A2E',
        'bg-secondary': '#16213E',
        'bg-accent': '#0F3460',
        'text-gold': '#D4AF37',
      },
      fontFamily: {
        'piece': ['"Noto Serif SC"', 'KaiTi', 'serif'],
        'ui': ['"Noto Sans SC"', '"PingFang SC"', 'sans-serif'],
      },
      animation: {
        'pulse-gold': 'pulse-gold 1.5s ease-in-out infinite',
        'check-warning': 'check-warning 0.6s ease-in-out infinite',
      },
      keyframes: {
        'pulse-gold': {
          '0%, 100%': { boxShadow: '0 0 0 0 rgba(212, 175, 55, 0.4)' },
          '50%': { boxShadow: '0 0 0 8px rgba(212, 175, 55, 0)' },
        },
        'check-warning': {
          '0%, 100%': { boxShadow: '0 0 0 4px rgba(255, 68, 68, 0.6)' },
          '50%': { boxShadow: '0 0 0 8px rgba(255, 68, 68, 0)' },
        },
      },
    },
  },
  plugins: [],
}
