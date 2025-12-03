'use client';

import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import rehypeHighlight from 'rehype-highlight';

interface MarkdownViewerProps {
  content: string;
}

export function MarkdownViewer({ content }: MarkdownViewerProps) {
  return (
    <div className="markdown-content prose prose-slate dark:prose-invert max-w-none prose-headings:font-bold prose-p:leading-relaxed">
      <style jsx global>{`
        .hljs {
          background: #0f172a !important;
          color: #e2e8f0 !important;
          padding: 1rem;
          border-radius: 0.75rem;
          overflow-x: auto;
        }
        .hljs-comment,
        .hljs-quote {
          color: #64748b;
          font-style: italic;
        }
        .hljs-keyword,
        .hljs-selector-tag,
        .hljs-subst {
          color: #c084fc;
          font-weight: bold;
        }
        .hljs-number,
        .hljs-literal,
        .hljs-variable,
        .hljs-template-variable,
        .hljs-tag .hljs-attr {
          color: #fb7185;
        }
        .hljs-string,
        .hljs-doctag {
          color: #34d399;
        }
        .hljs-title,
        .hljs-section,
        .hljs-selector-id {
          color: #60a5fa;
          font-weight: bold;
        }
        .hljs-type,
        .hljs-class .hljs-title {
          color: #fbbf24;
        }
        .hljs-tag,
        .hljs-name,
        .hljs-attribute {
          color: #60a5fa;
          font-weight: normal;
        }
        .hljs-regexp,
        .hljs-link {
          color: #34d399;
        }
        .hljs-symbol,
        .hljs-bullet {
          color: #fb7185;
        }
        .hljs-built_in,
        .hljs-builtin-name {
          color: #fbbf24;
        }
        .hljs-meta {
          color: #94a3b8;
        }
        .hljs-deletion {
          background: #7f1d1d;
        }
        .hljs-addition {
          background: #14532d;
        }
        .hljs-emphasis {
          font-style: italic;
        }
        .hljs-strong {
          font-weight: bold;
        }
      `}</style>
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        rehypePlugins={[rehypeHighlight]}
        components={{
          code({ node, inline, className, children, ...props }: any) {
            const match = /language-(\w+)/.exec(className || '');
            return !inline && match ? (
              <pre className="bg-slate-900 dark:bg-slate-950 rounded-xl p-0 overflow-x-auto border border-slate-800 dark:border-slate-700 my-4">
                <code className={className} {...props}>
                  {children}
                </code>
              </pre>
            ) : (
              <code className="bg-slate-100 dark:bg-slate-800 px-2 py-1 rounded text-sm font-mono text-pink-600 dark:text-pink-400 border border-slate-200 dark:border-slate-700" {...props}>
                {children}
              </code>
            );
          },
        }}
      >
        {content}
      </ReactMarkdown>
    </div>
  );
}

