# Documentation Writer Frontend

A Next.js 14 + TailwindCSS frontend for the hybrid AI documentation generator.

## Features

- GitHub repository URL input with validation
- Real-time progress tracking during documentation generation
- Beautiful Markdown viewer with syntax highlighting
- Multiple export options (PDF, Markdown, HTML)
- Copy-to-clipboard functionality
- Dark/Light mode support
- Fully responsive design

## Getting Started

1. Install dependencies:
```bash
npm install
```

2. Set your backend API URL in `.env.local` (optional, defaults to http://localhost:8004):
```
NEXT_PUBLIC_API_URL=http://localhost:8004
```

3. Run the development server:
```bash
npm run dev
```

4. Open [http://localhost:3005](http://localhost:3005) in your browser.

## Tech Stack

- Next.js 14 (App Router)
- React 18
- TypeScript
- TailwindCSS with @tailwindcss/typography
- Framer Motion (animations)
- React Markdown + remark-gfm + rehype-highlight
- jsPDF for PDF generation
- Glassmorphism UI design

