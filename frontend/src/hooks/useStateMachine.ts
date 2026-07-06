import { useState, useCallback } from 'react';

export type UIState = 'idle' | 'loading' | 'success' | 'error' | 'retry';

interface StateMachineOptions {
  initialState?: UIState;
  onError?: (error: string) => void;
  onSuccess?: () => void;
}

export function useStateMachine(options: StateMachineOptions = {}) {
  const [state, setState] = useState<UIState>(options.initialState || 'idle');
  const [error, setError] = useState<string | null>(null);

  const startLoading = useCallback(() => {
    setState('loading');
    setError(null);
  }, []);

  const setSuccess = useCallback(() => {
    setState('success');
    setError(null);
    if (options.onSuccess) options.onSuccess();
  }, [options]);

  const setFailure = useCallback((errorMessage: string) => {
    setState('error');
    setError(errorMessage);
    if (options.onError) options.onError(errorMessage);
  }, [options]);

  const triggerRetry = useCallback(() => {
    setState('retry');
    setError(null);
  }, []);
  
  const reset = useCallback(() => {
    setState('idle');
    setError(null);
  }, []);

  return {
    state,
    error,
    isIdle: state === 'idle',
    isLoading: state === 'loading' || state === 'retry',
    isSuccess: state === 'success',
    isError: state === 'error',
    isRetry: state === 'retry',
    startLoading,
    setSuccess,
    setFailure,
    triggerRetry,
    reset,
  };
}
