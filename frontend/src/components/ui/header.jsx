import React from 'react';
import Button from './button';


const Header = ({ user, onLogout, onLogin, sidebarOpen, toggleSidebar }) => {
  return (
    <header className="sticky top-0 z-30 w-full bg-white border-b border-gray-200">
      <div className="px-4 py-3 flex items-center justify-between">
        <div className="flex items-center">
          <Button 
            variant="ghost" 
            size="icon" 
            className="lg:hidden mr-2"
            onClick={toggleSidebar}
          >
            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M4 6h16M4 12h16M4 18h16"></path>
            </svg>
          </Button>
          <h1 className="text-xl font-bold">Dashboard</h1>
        </div>
        
        <div className="flex items-center space-x-4">
          {user ? (
            <>
              <span className="text-gray-700 hidden sm:block">Welcome, {user?.email || 'User'}!</span>
              <Button variant="destructive" size="sm" onClick={onLogout}>
                Logout
              </Button>
            </>
          ) : (
            <Button variant="default" size="sm" onClick={onLogin}>
              Login
            </Button>
          )}
        </div>
      </div>
    </header>
  );
};

export default Header;