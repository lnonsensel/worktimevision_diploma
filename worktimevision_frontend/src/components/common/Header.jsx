import React from 'react';
import { useAuth } from '../../context/AuthContext';
import './Header.css';

const Header = () => {
  const { user, logout } = useAuth();

  return (
    <header className="app-header">
      <div className="logo">WorkTimeVision</div>
      <div className="user-info">
        {user && (
          <>
            <span>{user.username}</span>
            <button onClick={logout} className="logout-btn">Выйти</button>
          </>
        )}
      </div>
    </header>
  );
};

export default Header;