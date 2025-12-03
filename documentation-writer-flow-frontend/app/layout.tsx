import type { Metadata } from "next";
import "./globals.css";
import { ThemeProvider } from "@/components/ThemeToggle";

export const metadata: Metadata = {
  title: "AI Documentation Generator",
  description: "Generate comprehensive documentation for your GitHub repositories using AI",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className="antialiased">
        <ThemeProvider defaultTheme="light">
          {children}
        </ThemeProvider>
      </body>
    </html>
  );
}

