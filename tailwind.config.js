/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
        display: ['Plus Jakarta Sans', 'Inter', 'system-ui', 'sans-serif'],
      },
      colors: {
        eco: {
          50: '#eefbf3',
          100: '#d6f5e3',
          200: '#b0eacc',
          300: '#7cd9ad',
          400: '#46c18b',
          500: '#22a66e',
          600: '#158658',
          700: '#126b48',
          800: '#11553b',
          900: '#0f4632',
        },
      },
    },
  },
  plugins: [],
};
