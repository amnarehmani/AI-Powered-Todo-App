'use client';

import React, { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { isAuthenticated, getUserFromToken } from '../../src/utils/tokenUtils';

const DashboardPage = () => {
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
          <h2 className="text-2xl font-bold text-gray-800 mb-6">Dashboard</h2>
          <p className="text-gray-600 mb-6">Manage your tasks efficiently</p>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
            <div className="bg-blue-50 p-6 rounded-lg">
              <h3 className="text-lg font-medium text-blue-800">Total Tasks</h3>
              <p className="text-3xl font-bold text-blue-600">0</p>
            </div>
            <div className="bg-green-50 p-6 rounded-lg">
              <h3 className="text-lg font-medium text-green-800">Completed</h3>
              <p className="text-3xl font-bold text-green-600">0</p>
            </div>
            <div className="bg-yellow-50 p-6 rounded-lg">
              <h3 className="text-lg font-medium text-yellow-800">Pending</h3>
              <p className="text-3xl font-bold text-yellow-600">0</p>
            </div>
          </div>

          <div className="mt-8">
            <a 
              href="/dashboard/tasks" 
              className="inline-block bg-blue-600 hover:bg-blue-700 text-white font-medium py-2 px-4 rounded-md"
            >
              View Tasks
            </a>
          </div>
        </div>
      </main>
    </div>
  );
};

export default DashboardPage;