'use client';

import { Suspense, useEffect, useState } from 'react';
import { useSearchParams, useRouter } from 'next/navigation';
import { motion } from 'framer-motion';
import { Header } from '@/components/Header';
import { GlassCard } from '@/components/GlassCard';
import { MarkdownViewer } from '@/components/MarkdownViewer';
import { DownloadMenu } from '@/components/DownloadMenu';

function ResultContent() {
  const searchParams = useSearchParams();
  const router = useRouter();
  const docs = searchParams.get('docs') || '';
  const repoUrl = searchParams.get('repoUrl') || '';
  const [isLoading, setIsLoading] = useState(false);

  // Force fresh data - reset state when repoUrl or docs changes
  // This ensures we never show stale documentation from previous sessions
  useEffect(() => {
    // Reset loading state when params change
    setIsLoading(false);
    
    // If we have a repoUrl but no docs, something went wrong
    if (repoUrl && !docs) {
      router.replace('/');
    }
  }, [docs, repoUrl, router]);

  const handleRegenerate = () => {
    router.push('/');
  };

  if (!docs) {
    return (
      <div className="min-h-screen relative overflow-hidden gradient-bg dark:gradient-bg-dark flex items-center justify-center px-4">
        <Header showBackButton />
        <GlassCard variant="strong" className="max-w-md w-full p-8 text-center">
          <p className="text-white/80 mb-6">No documentation found.</p>
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => router.push('/')}
            className="px-6 py-3 bg-gradient-to-r from-blue-500 to-purple-500 text-white font-semibold rounded-xl"
          >
            Generate New Documentation
          </motion.button>
        </GlassCard>
      </div>
    );
  }

  return (
    <div className="min-h-screen relative overflow-hidden bg-gradient-to-br from-blue-500 via-purple-500 to-pink-500 dark:from-blue-950 dark:via-purple-950 dark:to-pink-950">
      {/* Animated background blobs */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <motion.div
          className="absolute top-20 left-10 w-96 h-96 bg-blue-400/20 rounded-full blur-3xl"
          animate={{
            x: [0, 100, 0],
            y: [0, 50, 0],
          }}
          transition={{
            duration: 20,
            repeat: Infinity,
            ease: 'easeInOut',
          }}
        />
        <motion.div
          className="absolute bottom-20 right-10 w-96 h-96 bg-purple-400/20 rounded-full blur-3xl"
          animate={{
            x: [0, -100, 0],
            y: [0, -50, 0],
          }}
          transition={{
            duration: 20,
            repeat: Infinity,
            ease: 'easeInOut',
            delay: 2,
          }}
        />
      </div>

      <Header showBackButton />

      <div className="container mx-auto px-4 py-24 max-w-7xl">
        <div className="grid lg:grid-cols-3 gap-6">
          {/* Main Content - Markdown Viewer */}
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.6 }}
            className="lg:col-span-2"
          >
            <GlassCard variant="strong" className="p-6 md:p-10 lg:p-12 min-h-[80vh] max-h-[85vh] overflow-y-auto">
              <MarkdownViewer content={docs} />
            </GlassCard>
          </motion.div>

          {/* Sidebar - Download Menu */}
          <motion.div
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.6, delay: 0.2 }}
            className="lg:col-span-1"
          >
            <GlassCard variant="strong" className="p-6 sticky top-24">
              <DownloadMenu markdown={docs} onRegenerate={handleRegenerate} />
            </GlassCard>
          </motion.div>
        </div>
      </div>
    </div>
  );
}

export default function ResultPage() {
  return (
    <Suspense fallback={
      <div className="min-h-screen gradient-bg dark:gradient-bg-dark flex items-center justify-center">
        <div className="w-12 h-12 border-4 border-white/30 border-t-white rounded-full animate-spin" />
      </div>
    }>
      <ResultContent />
    </Suspense>
  );
}
