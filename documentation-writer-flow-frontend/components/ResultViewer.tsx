'use client';

import { useState, useEffect } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import { useTheme } from './ThemeProvider';
import { FileText, FileCode, FileDown, Copy, Check } from 'lucide-react';
import { downloadAsPDF, downloadAsMarkdown, downloadAsHTML } from '@/lib/downloadUtils';
import dynamic from 'next/dynamic';

// Dynamically import syntax highlighter to avoid SSR issues
const SyntaxHighlighter = dynamic(
  () => import('react-syntax-highlighter').then((mod) => mod.Prism),
  { ssr: false }
);

interface ResultViewerProps {
  markdown: string;
}

export function ResultViewer({ markdown }: ResultViewerProps) {
  const { resolvedTheme } = useTheme();
  const [copied, setCopied] = useState(false);
  const [darkStyle, setDarkStyle] = useState<any>(null);
  const [lightStyle, setLightStyle] = useState<any>(null);

  // Load syntax highlighting styles
  useEffect(() => {
    import('react-syntax-highlighter/dist/cjs/styles/prism/vsc-dark-plus').then((mod) => {
      setDarkStyle(mod.default);
    });
    import('react-syntax-highlighter/dist/cjs/styles/prism/vs').then((mod) => {
      setLightStyle(mod.default);
    });
  }, []);

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(markdown);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch (err) {
      console.error('Failed to copy:', err);
    }
  };

  const handleDownloadPDF = async () => {
    try {
      await downloadAsPDF(markdown, 'documentation.pdf');
    } catch (err) {
      console.error('Failed to download PDF:', err);
      alert('Failed to download PDF. Please try again.');
    }
  };

  const handleDownloadMarkdown = () => {
    downloadAsMarkdown(markdown, 'documentation.md');
  };

  const handleDownloadHTML = () => {
    downloadAsHTML(markdown, 'documentation.html', resolvedTheme === 'dark');
  };

  const syntaxStyle = resolvedTheme === 'dark' ? darkStyle : lightStyle;

  return (
    <div className="container mx-auto px-4 py-8 max-w-6xl">
      <div className="glass rounded-2xl shadow-2xl border border-white/30 dark:border-slate-700/50 overflow-hidden backdrop-blur-xl">
        {/* Header */}
        <div className="bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 px-6 py-5 flex flex-wrap items-center justify-between gap-4 relative overflow-hidden">
          <div className="absolute inset-0 bg-gradient-to-r from-blue-400/20 via-purple-400/20 to-pink-400/20 animate-pulse" />
          <h1 className="text-3xl font-extrabold text-white relative z-10 drop-shadow-lg">
            Generated Documentation
          </h1>
          <div className="flex flex-wrap items-center gap-3 relative z-10">
            <button
              onClick={handleCopy}
              className="px-5 py-2.5 bg-white/20 hover:bg-white/30 text-white rounded-xl transition-all duration-300 flex items-center gap-2 backdrop-blur-md border border-white/30 shadow-lg hover:shadow-xl transform hover:scale-105 active:scale-95 font-medium"
              title="Copy to clipboard"
            >
              {copied ? (
                <>
                  <Check className="w-4 h-4" />
                  <span>Copied!</span>
                </>
              ) : (
                <>
                  <Copy className="w-4 h-4" />
                  <span>Copy</span>
                </>
              )}
            </button>
            <button
              onClick={handleDownloadPDF}
              className="px-5 py-2.5 bg-white/20 hover:bg-white/30 text-white rounded-xl transition-all duration-300 flex items-center gap-2 backdrop-blur-md border border-white/30 shadow-lg hover:shadow-xl transform hover:scale-105 active:scale-95 font-medium"
              title="Download as PDF"
            >
              <FileDown className="w-4 h-4" />
              <span>PDF</span>
            </button>
            <button
              onClick={handleDownloadMarkdown}
              className="px-5 py-2.5 bg-white/20 hover:bg-white/30 text-white rounded-xl transition-all duration-300 flex items-center gap-2 backdrop-blur-md border border-white/30 shadow-lg hover:shadow-xl transform hover:scale-105 active:scale-95 font-medium"
              title="Download as Markdown"
            >
              <FileText className="w-4 h-4" />
              <span>MD</span>
            </button>
            <button
              onClick={handleDownloadHTML}
              className="px-5 py-2.5 bg-white/20 hover:bg-white/30 text-white rounded-xl transition-all duration-300 flex items-center gap-2 backdrop-blur-md border border-white/30 shadow-lg hover:shadow-xl transform hover:scale-105 active:scale-95 font-medium"
              title="Download as HTML"
            >
              <FileCode className="w-4 h-4" />
              <span>HTML</span>
            </button>
          </div>
        </div>

        {/* Content */}
        <div className="p-6 md:p-10 lg:p-12 bg-white/50 dark:bg-slate-900/50 backdrop-blur-sm animate-fade-in">
          <div className="markdown-content prose prose-slate dark:prose-invert max-w-none prose-headings:font-extrabold prose-h1:text-4xl prose-h2:text-3xl prose-h3:text-2xl prose-p:leading-relaxed">
            <ReactMarkdown
              remarkPlugins={[remarkGfm]}
              components={{
                code({ node, inline, className, children, ...props }: any) {
                  const match = /language-(\w+)/.exec(className || '');
                  const language = match ? match[1] : '';
                  
                  if (!inline && language && SyntaxHighlighter && syntaxStyle) {
                    return (
                      <SyntaxHighlighter
                        style={syntaxStyle}
                        language={language}
                        PreTag="div"
                        {...props}
                      >
                        {String(children).replace(/\n$/, '')}
                      </SyntaxHighlighter>
                    );
                  }
                  
                  return (
                    <code className={className} {...props}>
                      {children}
                    </code>
                  );
                },
              }}
            >
              {markdown}
            </ReactMarkdown>
          </div>
        </div>
      </div>
    </div>
  );
}
