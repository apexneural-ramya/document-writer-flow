'use client';

import { motion } from 'framer-motion';
import { ReactNode } from 'react';

interface GlassCardProps {
  children: ReactNode;
  className?: string;
  variant?: 'default' | 'strong';
  delay?: number;
}

export function GlassCard({ children, className = '', variant = 'default', delay = 0 }: GlassCardProps) {
  const glassClass = variant === 'strong' ? 'glass-strong' : 'glass';

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.6, delay }}
      className={`${glassClass} ${className}`}
    >
      {children}
    </motion.div>
  );
}

