// import React from 'react';
// import { Outlet } from 'react-router-dom';
// import Header from './Header';
// import Sidebar from './Sidebar';
// import './Layout.css';

// const Layout = ({ children }) => {
//   return (
//     <div className="app-layout">
//       <Header />
//       <div className="main-container">
//         <Sidebar />
//         <main className="content">
//           {children || <Outlet />}
//         </main>
//       </div>
//     </div>
//   );
// };

// export default Layout;

import React from 'react';
import { Outlet } from 'react-router-dom';
import Header from './Header';
import Sidebar from './Sidebar';
import './Layout.css';

const Layout = () => { // Убрали children из пропсов
  return (
    <div className="app-layout">
      <Header />
      <div className="main-container">
        <Sidebar />
        <main className="content">
          <Outlet /> {/* Оставили только Outlet */}
        </main>
      </div>
    </div>
  );
};

export default Layout;