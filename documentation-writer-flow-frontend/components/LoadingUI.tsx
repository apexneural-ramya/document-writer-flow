'use client';

import { ThemeToggle } from './ThemeToggle';

interface LoadingUIProps {
  currentStep: string;
}

const steps = [
  'Reading repository...',
  'Analyzing code using local LLM...',
  'Generating final documentation...',
];

export function LoadingUI({ currentStep }: LoadingUIProps) {
  const currentStepIndex = steps.findIndex(step => 
    currentStep.toLowerCase().includes(step.toLowerCase().split('...')[0].toLowerCase())
  );

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-purple-50 dark:from-slate-950 dark:via-blue-950 dark:to-purple-950 flex flex-col items-center justify-center p-4 relative overflow-hidden">
      {/* Animated background */}
      <div className="absolute inset-0 gradient-animate -z-10" />
      
      {/* Floating gradient orbs */}
      <div className="absolute top-20 left-10 w-96 h-96 bg-blue-300 dark:bg-blue-900 rounded-full mix-blend-multiply dark:mix-blend-soft-light filter blur-3xl opacity-20 animate-pulse -z-10" />
      <div className="absolute bottom-20 right-10 w-96 h-96 bg-purple-300 dark:bg-purple-900 rounded-full mix-blend-multiply dark:mix-blend-soft-light filter blur-3xl opacity-20 animate-pulse -z-10" style={{ animationDelay: '2s' }} />
      
      <div className="absolute top-4 right-4 z-20">
        <ThemeToggle />
      </div>

      <div className="w-full max-w-2xl animate-fade-in">
        <div className="glass rounded-2xl shadow-2xl p-8 md:p-12 border border-white/30 dark:border-slate-700/50 backdrop-blur-xl">
          <div className="text-center mb-10">
            <div className="inline-block mb-6 relative">
              <div className="absolute inset-0 bg-blue-500/20 dark:bg-blue-400/20 rounded-full blur-2xl animate-pulse" />
              <div className="relative w-24 h-24">
                <div className="absolute inset-0 border-4 border-blue-200/50 dark:border-blue-900/50 rounded-full" />
                <div className="absolute inset-0 border-4 border-blue-600 dark:border-blue-400 border-t-transparent rounded-full animate-spin" style={{ animationDuration: '1s' }} />
                <div className="absolute inset-2 border-2 border-purple-400/30 dark:border-purple-500/30 border-r-transparent rounded-full animate-spin" style={{ animationDuration: '1.5s', animationDirection: 'reverse' }} />
              </div>
            </div>
            <h2 className="text-3xl md:text-4xl font-extrabold bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 dark:from-blue-400 dark:via-purple-400 dark:to-pink-400 bg-clip-text text-transparent mb-3">
              Generating Documentation
            </h2>
            <p className="text-lg text-slate-600 dark:text-slate-300 font-medium">
              This may take a few minutes...
            </p>
          </div>

          <div className="space-y-3">
            {steps.map((step, index) => {
              const isActive = index === currentStepIndex;
              const isCompleted = currentStepIndex > index;

              return (
                <div
                  key={index}
                  className={`flex items-center space-x-4 p-5 rounded-xl transition-all duration-300 ${
                    isActive
                      ? 'bg-gradient-to-r from-blue-50 to-purple-50 dark:from-blue-900/30 dark:to-purple-900/30 border-2 border-blue-400 dark:border-blue-500 shadow-lg shadow-blue-500/20 scale-[1.02]'
                      : isCompleted
                      ? 'bg-gradient-to-r from-green-50 to-emerald-50 dark:from-green-900/30 dark:to-emerald-900/30 border-2 border-green-400 dark:border-green-500'
                      : 'bg-slate-50/50 dark:bg-slate-800/50 border-2 border-slate-200 dark:border-slate-700'
                  }`}
                >
                  <div className="flex-shrink-0">
                    {isCompleted ? (
                      <div className="w-8 h-8 rounded-full bg-gradient-to-br from-green-400 to-emerald-500 flex items-center justify-center shadow-lg shadow-green-500/50">
                        <svg className="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={3} d="M5 13l4 4L19 7" />
                        </svg>
                      </div>
                    ) : isActive ? (
                      <div className="relative w-8 h-8">
                        <div className="absolute inset-0 border-[3px] border-blue-500 dark:border-blue-400 border-t-transparent rounded-full animate-spin" />
                        <div className="absolute inset-1 border-2 border-purple-400 dark:border-purple-500 border-r-transparent rounded-full animate-spin" style={{ animationDirection: 'reverse', animationDuration: '0.8s' }} />
                      </div>
                    ) : (
                      <div className="w-8 h-8 rounded-full border-2 border-slate-300 dark:border-slate-600 bg-white dark:bg-slate-700" />
                    )}
                  </div>
                  <span
                    className={`font-semibold text-base ${
                      isActive
                        ? 'text-blue-900 dark:text-blue-100'
                        : isCompleted
                        ? 'text-green-900 dark:text-green-100'
                        : 'text-slate-500 dark:text-slate-400'
                    }`}
                  >
                    {step}
                  </span>
                </div>
              );
            })}
          </div>
        </div>
      </div>
    </div>
  );
}

