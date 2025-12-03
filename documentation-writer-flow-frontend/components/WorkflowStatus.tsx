'use client';

import { motion } from 'framer-motion';
import { CheckCircle2, Loader2, Circle } from 'lucide-react';

type WorkflowStep = 'clone' | 'analyze' | 'embeddings' | 'plan' | 'write' | 'quality' | 'save';
type StepStatus = 'idle' | 'running' | 'done' | 'error';

interface WorkflowStatusProps {
  currentStep: WorkflowStep;
  status: StepStatus;
}

interface Step {
  id: WorkflowStep;
  label: string;
  description: string;
}

const steps: Step[] = [
  {
    id: 'clone',
    label: 'Clone Repository',
    description: 'Downloading repository from GitHub...',
  },
  {
    id: 'analyze',
    label: 'Analyze Codebase',
    description: 'Scanning code structure and files...',
  },
  {
    id: 'embeddings',
    label: 'Create Embeddings',
    description: 'Processing code with AI embeddings...',
  },
  {
    id: 'plan',
    label: 'Plan Documentation',
    description: 'Designing documentation structure...',
  },
  {
    id: 'write',
    label: 'Write Documentation',
    description: 'Generating comprehensive documentation...',
  },
  {
    id: 'quality',
    label: 'Quality Check',
    description: 'Reviewing and refining documentation...',
  },
  {
    id: 'save',
    label: 'Save Files',
    description: 'Finalizing and saving documentation...',
  },
];

export function WorkflowStatus({ currentStep, status }: WorkflowStatusProps) {
  const getStepIndex = (step: WorkflowStep): number => {
    return steps.findIndex((s) => s.id === step);
  };

  const currentStepIndex = getStepIndex(currentStep);

  const getStepStatus = (stepIndex: number): StepStatus => {
    if (stepIndex < currentStepIndex) return 'done';
    if (stepIndex === currentStepIndex) return status;
    return 'idle';
  };

  return (
    <div className="space-y-4">
      {steps.map((step, index) => {
        const stepStatus = getStepStatus(index);
        const isActive = stepStatus === 'running';
        const isDone = stepStatus === 'done';
        const isError = stepStatus === 'error';
        const isIdle = stepStatus === 'idle';

        return (
          <motion.div
            key={step.id}
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: index * 0.1 }}
            className={`flex items-start gap-4 p-5 rounded-xl border-2 transition-all duration-500 ${
              isActive
                ? 'bg-gradient-to-r from-blue-500/20 via-purple-500/20 to-pink-500/20 border-blue-400/50 shadow-lg shadow-blue-500/20 scale-[1.02]'
                : isDone
                ? 'bg-gradient-to-r from-green-500/10 via-emerald-500/10 to-teal-500/10 border-green-400/30'
                : isError
                ? 'bg-red-500/10 border-red-400/50'
                : 'bg-slate-500/5 border-slate-300/20 dark:border-slate-600/20'
            }`}
          >
            {/* Status Icon */}
            <div className="flex-shrink-0 mt-0.5">
              {isDone ? (
                <motion.div
                  initial={{ scale: 0 }}
                  animate={{ scale: 1 }}
                  className="w-8 h-8 rounded-full bg-gradient-to-br from-green-400 to-emerald-500 flex items-center justify-center shadow-lg shadow-green-500/50"
                >
                  <CheckCircle2 className="w-5 h-5 text-white" />
                </motion.div>
              ) : isActive ? (
                <div className="relative w-8 h-8">
                  <motion.div
                    className="absolute inset-0 border-[3px] border-blue-500 border-t-transparent rounded-full"
                    animate={{ rotate: 360 }}
                    transition={{ duration: 1, repeat: Infinity, ease: 'linear' }}
                  />
                  <motion.div
                    className="absolute inset-1 border-2 border-purple-400 border-r-transparent rounded-full"
                    animate={{ rotate: -360 }}
                    transition={{ duration: 0.8, repeat: Infinity, ease: 'linear' }}
                  />
                  {/* Pulsing glow effect */}
                  <motion.div
                    className="absolute inset-0 rounded-full bg-blue-500/30"
                    animate={{ scale: [1, 1.3, 1], opacity: [0.5, 0, 0.5] }}
                    transition={{ duration: 2, repeat: Infinity }}
                  />
                </div>
              ) : isError ? (
                <div className="w-8 h-8 rounded-full bg-red-500 flex items-center justify-center">
                  <span className="text-white font-bold text-sm">✕</span>
                </div>
              ) : (
                <div className="w-8 h-8 rounded-full border-2 border-slate-300 dark:border-slate-600 bg-transparent" />
              )}
            </div>

            {/* Step Content */}
            <div className="flex-1">
              <h3
                className={`font-semibold text-base mb-1 ${
                  isActive
                    ? 'text-blue-700 dark:text-blue-300'
                    : isDone
                    ? 'text-green-700 dark:text-green-300'
                    : isError
                    ? 'text-red-700 dark:text-red-300'
                    : 'text-slate-500 dark:text-slate-400'
                }`}
              >
                {step.label}
              </h3>
              {(isActive || isDone) && !isError && (
                <p className="text-sm text-slate-600 dark:text-slate-400">
                  {step.description}
                </p>
              )}
            </div>
          </motion.div>
        );
      })}
    </div>
  );
}

