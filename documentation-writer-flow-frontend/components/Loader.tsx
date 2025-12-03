'use client';

import { motion } from 'framer-motion';

interface LoaderProps {
  currentStep: string;
}

const steps = [
  'Cloning repository…',
  'Analyzing code with AI…',
  'Creating structure…',
  'Finalizing documentation…',
];

export function Loader({ currentStep }: LoaderProps) {
  const currentStepIndex = steps.findIndex((step) =>
    currentStep.toLowerCase().includes(step.toLowerCase().split('…')[0].toLowerCase())
  );

  return (
    <div className="space-y-4">
      {steps.map((step, index) => {
        const isActive = index === currentStepIndex;
        const isCompleted = currentStepIndex > index;
        const isPending = currentStepIndex < index;

        return (
          <motion.div
            key={index}
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: index * 0.1 }}
            className={`flex items-center gap-4 p-4 rounded-xl transition-all duration-500 ${
              isActive
                ? 'glass-strong bg-blue-500/10 dark:bg-blue-400/10 border-blue-500/50'
                : isCompleted
                ? 'glass bg-green-500/10 dark:bg-green-400/10 border-green-500/30'
                : 'glass bg-slate-500/5 dark:bg-slate-400/5 border-slate-300/20 dark:border-slate-600/20'
            }`}
          >
            <div className="flex-shrink-0">
              {isCompleted ? (
                <motion.div
                  initial={{ scale: 0 }}
                  animate={{ scale: 1 }}
                  className="w-6 h-6 rounded-full bg-gradient-to-br from-green-400 to-emerald-500 flex items-center justify-center"
                >
                  <svg className="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={3} d="M5 13l4 4L19 7" />
                  </svg>
                </motion.div>
              ) : isActive ? (
                <div className="relative w-6 h-6">
                  <motion.div
                    className="absolute inset-0 border-2 border-blue-500 border-t-transparent rounded-full"
                    animate={{ rotate: 360 }}
                    transition={{ duration: 1, repeat: Infinity, ease: 'linear' }}
                  />
                  <motion.div
                    className="absolute inset-1 border-2 border-purple-400 border-r-transparent rounded-full"
                    animate={{ rotate: -360 }}
                    transition={{ duration: 0.8, repeat: Infinity, ease: 'linear' }}
                  />
                </div>
              ) : (
                <div className="w-6 h-6 rounded-full border-2 border-slate-300 dark:border-slate-600 bg-transparent" />
              )}
            </div>
            <span
              className={`font-medium ${
                isActive
                  ? 'text-blue-700 dark:text-blue-300'
                  : isCompleted
                  ? 'text-green-700 dark:text-green-300'
                  : 'text-slate-500 dark:text-slate-400'
              }`}
            >
              {step}
            </span>
          </motion.div>
        );
      })}
    </div>
  );
}

