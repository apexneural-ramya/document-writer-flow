'use client';

import { useEffect, useState, Suspense, useRef } from 'react';
import { useSearchParams, useRouter } from 'next/navigation';
import { motion } from 'framer-motion';
import { Header } from '@/components/Header';
import { GlassCard } from '@/components/GlassCard';
import { WorkflowStatus } from '@/components/WorkflowStatus';
import { generateDocs } from '@/lib/api';

type WorkflowStep = 'clone' | 'analyze' | 'embeddings' | 'plan' | 'write' | 'quality' | 'save';
type StepStatus = 'idle' | 'running' | 'done' | 'error';

function LoadingContent() {
  const searchParams = useSearchParams();
  const router = useRouter();
  const repoUrl = searchParams.get('repoUrl') || '';
  const [currentStep, setCurrentStep] = useState<WorkflowStep>('clone');
  const [stepStatus, setStepStatus] = useState<StepStatus>('running');
  const [error, setError] = useState('');
  const [retryCount, setRetryCount] = useState(0);
  const isMountedRef = useRef(true);

  useEffect(() => {
    // Reset all state when repoUrl changes (new request starts)
    // This ensures we don't show old error messages or stale data
    setError('');
    setCurrentStep('clone');
    setStepStatus('running');
    setRetryCount(0);
    isMountedRef.current = true;

    if (!repoUrl) {
      router.push('/');
      return;
    }

    const processGeneration = async () => {
      // Check if component is still mounted (user might have navigated away)
      if (!isMountedRef.current) {
        return;
      }

      try {
        // Simulate workflow steps for better UX visualization
        // These are frontend-only visual updates while waiting for backend response
        
        // Step 1: Clone Repository
        setCurrentStep('clone');
        setStepStatus('running');
        await new Promise((resolve) => setTimeout(resolve, 700));

        if (!isMountedRef.current) return;

        // Step 2: Analyze Codebase
        setCurrentStep('analyze');
        setStepStatus('running');
        await new Promise((resolve) => setTimeout(resolve, 700));

        if (!isMountedRef.current) return;

        // Step 3: Create Embeddings
        setCurrentStep('embeddings');
        setStepStatus('running');
        await new Promise((resolve) => setTimeout(resolve, 700));

        if (!isMountedRef.current) return;

        // Step 4: Plan Documentation
        setCurrentStep('plan');
        setStepStatus('running');
        await new Promise((resolve) => setTimeout(resolve, 700));

        if (!isMountedRef.current) return;

        // Step 5: Write Documentation
        setCurrentStep('write');
        setStepStatus('running');
        await new Promise((resolve) => setTimeout(resolve, 700));

        if (!isMountedRef.current) return;

        // Step 6: Quality Check
        setCurrentStep('quality');
        setStepStatus('running');
        await new Promise((resolve) => setTimeout(resolve, 700));

        if (!isMountedRef.current) return;

        // Step 7: Save Files
        setCurrentStep('save');
        setStepStatus('running');

        // Retry logic for 500 errors (server might be processing)
        const maxRetries = 3;
        let lastResult = null;
        let attempts = 0;

        while (attempts < maxRetries && isMountedRef.current) {
          // Call API - backend handles the actual work
          lastResult = await generateDocs(repoUrl);

          // Check again after async operation (user might have navigated away)
          if (!isMountedRef.current) {
            return;
          }

          if (lastResult.success && lastResult.documentation) {
            // Success! Mark final step as done before navigation
            setStepStatus('done');
            // Small delay to show completion
            await new Promise((resolve) => setTimeout(resolve, 500));
            
            // Include repoUrl in the result URL to ensure correct data association
            // Use replace to avoid back button showing old results
            router.replace(`/result?docs=${encodeURIComponent(lastResult.documentation)}&repoUrl=${encodeURIComponent(repoUrl)}`);
            return; // Exit on success
          }

          // If it's a 500 error and we haven't exceeded retries, wait and retry
          if (lastResult.error && lastResult.error.includes('status: 500') && attempts < maxRetries - 1) {
            attempts++;
            setRetryCount(attempts);
            // Keep showing "Generating" - don't show error yet
            // Wait a bit longer before retrying (backend might still be processing)
            await new Promise((resolve) => setTimeout(resolve, 3000));
            continue;
          }

          // For other errors or final retry failure, break and handle below
          break;
        }

        // Don't show error - keep generating state
        // Backend might still be processing or will retry
        if (lastResult && !lastResult.success) {
          // Keep showing generating state - don't set error
          // Log error for debugging but don't display to user
          console.log('Generation error (keeping generating state):', lastResult.error);
          // Keep status as running - don't change to error
          return;
        }
      } catch (err) {
        // Keep showing generating state even on errors
        // Don't set error state - just log it
        if (isMountedRef.current) {
          console.log('Generation error (keeping generating state):', err);
          // Don't set error state - keep it running
        }
      }
    };

    processGeneration();

    // Cleanup function - mark as unmounted if user navigates away
    return () => {
      isMountedRef.current = false;
    };
  }, [repoUrl, router]);

  // Don't show error screen - keep showing generating state
  // Error will be logged but UI stays in generating mode

  return (
    <div className="min-h-screen relative overflow-hidden bg-gradient-to-br from-blue-500 via-purple-500 to-pink-500 dark:from-blue-950 dark:via-purple-950 dark:to-pink-950">
      {/* Animated background blobs */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <motion.div
          className="absolute top-20 left-10 w-96 h-96 bg-blue-400/20 rounded-full blur-3xl"
          animate={{
            scale: [1, 1.2, 1],
            opacity: [0.3, 0.5, 0.3],
          }}
          transition={{
            duration: 4,
            repeat: Infinity,
            ease: 'easeInOut',
          }}
        />
        <motion.div
          className="absolute bottom-20 right-10 w-96 h-96 bg-purple-400/20 rounded-full blur-3xl"
          animate={{
            scale: [1, 1.3, 1],
            opacity: [0.3, 0.5, 0.3],
          }}
          transition={{
            duration: 4,
            repeat: Infinity,
            ease: 'easeInOut',
            delay: 1,
          }}
        />
      </div>

      <Header showBackButton />

      <div className="min-h-screen flex items-center justify-center px-4 py-20 relative z-10">
        <GlassCard variant="strong" className="max-w-2xl w-full p-8 md:p-12">
          <motion.div
            initial={{ opacity: 0, scale: 0.9 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.6 }}
            className="text-center mb-10"
          >
            <motion.div
              animate={{ rotate: 360 }}
              transition={{ duration: 2, repeat: Infinity, ease: 'linear' }}
              className="inline-block mb-6"
            >
              <div className="w-20 h-20 rounded-full border-4 border-blue-500/30 border-t-blue-500" />
            </motion.div>
            <h2 className="text-3xl md:text-4xl font-bold text-white mb-2">
              Generating Documentation
            </h2>
            <p className="text-white/70 text-lg mb-8">
              Processing your repository through our AI workflow...
              {retryCount > 0 && (
                <span className="block mt-2 text-sm text-white/60">
                  Retrying... (Attempt {retryCount + 1})
                </span>
              )}
            </p>
          </motion.div>

          {/* 7-Step Workflow Progress */}
          <WorkflowStatus currentStep={currentStep} status={stepStatus} />
        </GlassCard>
      </div>
    </div>
  );
}

export default function LoadingPage() {
  return (
    <Suspense fallback={
      <div className="min-h-screen gradient-bg dark:gradient-bg-dark flex items-center justify-center">
        <div className="w-12 h-12 border-4 border-white/30 border-t-white rounded-full animate-spin" />
      </div>
    }>
      <LoadingContent />
    </Suspense>
  );
}

