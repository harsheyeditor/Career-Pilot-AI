/**
 * CareerPilot AI — Frontend Utilities
 * Reusable helper functions.
 */

import { type ClassValue, clsx } from 'clsx'
import { twMerge } from 'tailwind-merge'

/**
 * Combines class names with Tailwind merge.
 * Use instead of raw className concatenation.
 */
export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}

/**
 * Format currency in Indian locale (LPA).
 */
export function formatSalaryLPA(value: number): string {
  return `₹${value.toFixed(1)} LPA`
}

/**
 * Truncate a string to a given length.
 */
export function truncate(str: string, length: number): string {
  return str.length > length ? `${str.slice(0, length)}...` : str
}
