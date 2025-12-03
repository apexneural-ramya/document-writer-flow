'use client';

import { FileDown, FileText, FileCode, Copy, Check, RefreshCw } from 'lucide-react';
import { useState } from 'react';
import { motion } from 'framer-motion';
import { downloadAsPDF, downloadAsMarkdown, downloadAsHTML } from '@/lib/downloadUtils';
import { useTheme } from './ThemeToggle';

interface DownloadMenuProps {
  markdown: string;
  onRegenerate?: () => void;
}

export function DownloadMenu({ markdown, onRegenerate }: DownloadMenuProps) {
  const [copied, setCopied] = useState(false);
  const { resolvedTheme } = useTheme();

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

  const buttons = [
    {
      icon: copied ? Check : Copy,
      label: copied ? 'Copied!' : 'Copy',
      onClick: handleCopy,
      className: 'bg-blue-500/10 hover:bg-blue-500/20 border-blue-500/30',
    },
    {
      icon: FileDown,
      label: 'PDF',
      onClick: handleDownloadPDF,
      className: 'bg-purple-500/10 hover:bg-purple-500/20 border-purple-500/30',
    },
    {
      icon: FileText,
      label: 'Markdown',
      onClick: () => downloadAsMarkdown(markdown, 'documentation.md'),
      className: 'bg-pink-500/10 hover:bg-pink-500/20 border-pink-500/30',
    },
    {
      icon: FileCode,
      label: 'HTML',
      onClick: () => downloadAsHTML(markdown, 'documentation.html', resolvedTheme === 'dark'),
      className: 'bg-cyan-500/10 hover:bg-cyan-500/20 border-cyan-500/30',
    },
  ];

  return (
    <div className="space-y-4">
      <h3 className="text-lg font-semibold text-slate-900 dark:text-slate-100 mb-4">Export</h3>
      <div className="space-y-2">
        {buttons.map((button, index) => (
          <motion.button
            key={index}
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: index * 0.1 }}
            whileHover={{ scale: 1.02 }}
            whileTap={{ scale: 0.98 }}
            onClick={button.onClick}
            className={`w-full flex items-center gap-3 p-4 rounded-xl glass border ${button.className} transition-all duration-300`}
          >
            <button.icon className="w-5 h-5" />
            <span className="font-medium">{button.label}</span>
          </motion.button>
        ))}
      </div>
      {onRegenerate && (
        <motion.button
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.4 }}
          whileHover={{ scale: 1.02 }}
          whileTap={{ scale: 0.98 }}
          onClick={onRegenerate}
          className="w-full flex items-center justify-center gap-3 p-4 rounded-xl glass border border-slate-300/30 dark:border-slate-600/30 hover:bg-slate-500/10 dark:hover:bg-slate-400/10 transition-all duration-300 mt-6"
        >
          <RefreshCw className="w-5 h-5" />
          <span className="font-medium">Regenerate</span>
        </motion.button>
      )}
    </div>
  );
}

