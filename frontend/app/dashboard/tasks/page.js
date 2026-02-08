'use client';

import React, { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { isAuthenticated, getUserFromToken } from '../../../src/utils/tokenUtils';
import TaskList from '../../../src/components/TaskList/TaskList';

const TasksPage = () => {
  const router = useRouter();
  const [user, setUser] = useState(null);
  
  useEffect(() => {
    // Check if user is authenticated
    if (!isAuthenticated()) {
      router.push('/auth/signin');
      return;
    }
    
    const userData = getUserFromToken();
    setUser(userData);
  }, []);

  const handleLogout = () => {
    // Clear tokens and redirect to login
    localStorage.removeItem('authToken');
    localStorage.removeItem('refreshToken');
    router.push('/auth/signin');
  };

  if (!user) {
    return null; // Render nothing while checking authentication
  }

  // Extract user ID from token
  const userId = user?.sub || null;

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Navigation Bar */}
      <nav className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex items-center">
              <h1 className="text-xl font-bold text-gray-900">Todo App</h1>
            </div>
            <div className="flex items-center space-x-4">
              <span className="text-gray-700">Welcome, {user?.email || 'User'}!</span>
              <button
                onClick={handleLogout}
                className="bg-red-600 hover:bg-red-700 text-white px-4 py-2 rounded-md text-sm font-medium"
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      </nav>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-2xl font-bold text-gray-800 mb-6">My Tasks</h2>
          
          {userId ? (
            <TaskList userId={userId} />
          ) : (
            <div className="text-center py-12">
              <p className="text-gray-500 text-lg">Unable to load tasks. User information not available.</p>
            </div>
          )}
        </div>
      </main>
    </div>
  );
};

export default TasksPage;