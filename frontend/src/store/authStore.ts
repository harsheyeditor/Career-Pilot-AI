import { create } from 'zustand';

interface User {
  id: string;
  name: string;
  email: string;
  // add other fields if necessary
}

interface AuthState {
  user: User | null;
  setUser: (user: User | null) => void;
}

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  setUser: (user) => set({ user }),
}));
