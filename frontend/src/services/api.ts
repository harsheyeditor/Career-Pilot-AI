import axios from 'axios';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1';

export const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Response interceptor to unwrap universal APIResponse format and handle errors
api.interceptors.response.use(
  (response) => {
    // Automatically unwrap our universal APIResponse format if present
    if (response.data && response.data.success !== undefined && response.data.data !== undefined) {
      response.data = response.data.data;
    }
    return response;
  },
  (error) => {
    // Standardize 500 and network errors
    if (!error.response) {
      error.message = 'Network Error: Please check your internet connection.';
    } else if (error.response.status >= 500) {
      error.message = 'Server Error: We are experiencing technical difficulties. Please try again later.';
    } else if (error.response.data && error.response.data.detail) {
      error.message = error.response.data.detail;
    }
    
    return Promise.reject(error);
  }
);
