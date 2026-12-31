/** @type {import('tailwindcss').Config} */
module.exports = {
  darkMode: ['selector', '[data-theme="dark"]'],
  content: [
    '../../templates/home.html',
    '../../templates/page_detail.html',
    '../../frontend_django/pages_data.py',
    '../assets/js/landing.js',
  ],
  theme: {
    extend: {
      colors: {
        paper: '#EFEBE0',
        ink: '#141A2E',
        'ink-card': '#1B223C',
        brass: '#A9812C',
        oxide: '#8C3A2C',
        'oxide-hover': '#732F23',
        'oxide-dark-hover': '#9E4535',
        slate: '#5B6472',
        'slate-dark': '#8B95A5',
        line: '#C7BFAC',
        'line-strong': '#B4AA94',
        'line-dark': '#2A324B',
        'line-dark-strong': '#364163',
        'logo-mark': '#58C4C3', /* Official logo mark ONLY. Never use for general UI. */
      },
      fontFamily: {
        serif: ['"Source Serif 4"', 'Georgia', '"Times New Roman"', 'serif'],
        sans: ['"IBM Plex Sans"', 'system-ui', '-apple-system', '"Segoe UI"', 'sans-serif'],
      },
      borderRadius: {
        card: '16px',
        btn: '12px',
      },
      maxWidth: {
        site: '1180px',
      },
      boxShadow: {
        oxide: '0 6px 16px rgba(140, 58, 44, 0.2)',
        'oxide-dark': '0 0 20px rgba(140, 58, 44, 0.3)',
      },
    },
  },
  plugins: [],
};
