// frontend/src/services/apiClient.js
import axios from 'axios';
import { getToken, setToken, removeToken } from '../utils/tokenUtils';

// Create an axios instance with base configuration
const apiClient = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api',
  timeout: 10000, // 10 seconds timeout
  headers: {
    'Content-Type': 'application/json',
  },
});

// Variable to track if a token refresh is in progress
let isRefreshing = false;
let failedQueue = [];

const processQueue = (error, token = null) => {
  failedQueue.forEach(prom => {
    if (error) {
      prom.reject(error);
    } else {
      prom.resolve(token);
    }
  });

  failedQueue = [];
};

// Request interceptor to add JWT token to all requests
apiClient.interceptors.request.use(
  (config) => {
    const token = getToken(); // Using the updated token utility
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle common responses
apiClient.interceptors.response.use(
  (response) => {
    return response;
  },
  async (error) => {
    const originalRequest = error.config;

    if (error.response?.status === 401 && !originalRequest._retry) {
      if (isRefreshing) {
        // If a refresh is already in progress, queue this request
        return new Promise((resolve, reject) => {
          failedQueue.push({ resolve, reject });
        })
        .then(token => {
          originalRequest.headers.Authorization = `Bearer ${token}`;
          return apiClient(originalRequest);
        })
        .catch(err => {
          return Promise.reject(err);
        });
      }

      originalRequest._retry = true;
      isRefreshing = true;

      // Attempt to refresh the token
      const refreshToken = localStorage.getItem('refreshToken');
      if (refreshToken) {
        try {
          const response = await axios.post(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/auth/refresh`, {
            refresh_token: refreshToken
          });

          if (response.data.success) {
            const newAccessToken = response.data.data.token;
            const newRefreshToken = response.data.data.refresh_token;

            // Update tokens in storage
            setToken(newAccessToken);
            localStorage.setItem('refreshToken', newRefreshToken);

            // Update the original request with the new token
            originalRequest.headers.Authorization = `Bearer ${newAccessToken}`;

            // Process the queued requests
            processQueue(null, newAccessToken);

            // Retry the original request
            return apiClient(originalRequest);
          } else {
            throw new Error('Token refresh failed');
          }
        } catch (refreshError) {
          // If refresh fails, clear tokens and redirect to login
          removeToken();
          localStorage.removeItem('refreshToken');
          processQueue(refreshError, null);

          // Redirect to login page
          window.location.href = '/auth/signin';
          return Promise.reject(refreshError);
        } finally {
          isRefreshing = false;
        }
      } else {
        // No refresh token available, redirect to login
        removeToken();
        window.location.href = '/auth/signin';
        isRefreshing = false;
        return Promise.reject(error);
      }
    }

    return Promise.reject(error);
  }
);

export default apiClient;