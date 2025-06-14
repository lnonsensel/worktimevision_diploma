// import React from 'react';
// import { Routes, Route } from 'react-router-dom';
// import { ProtectedRoute } from './routes';
// import Layout from './components/common/Layout';
// import Dashboard from './pages/Dashboard';
// import Login from './pages/Login';
// import Cameras from './pages/Cameras';
// import Employees from './pages/Employees';
// import Reports from './pages/Reports';
// import Settings from './pages/Settings';

// function App() {
//   return (
//     <Routes>
//       <Route path="/login" element={<Login />} />
//       <Route element={<ProtectedRoute><Layout /></ProtectedRoute>}>
//         <Route path="/" element={<Dashboard />} />
//         <Route path="/cameras" element={<Cameras />} />
//         <Route path="/employees" element={<Employees />} />
//         <Route path="/reports" element={<Reports />} />
//         <Route path="/settings" element={<Settings />} />
//       </Route>
//     </Routes>
//   );
// }

// export default App;


import React from 'react';
import { Routes, Route } from 'react-router-dom';
import { ProtectedRoute } from './routes';
import Layout from './components/common/Layout';
import Dashboard from './pages/Dashboard';
import Login from './pages/Login';
import Cameras from './pages/Cameras';
import Employees from './pages/Employees';
import Reports from './pages/Reports';
import Settings from './pages/Settings';

function App() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route element={<ProtectedRoute><Layout /></ProtectedRoute>}>
        <Route path="/" element={<Dashboard title="Рабочий стол" />} />
        <Route path="/cameras" element={<Cameras title="Управление камерами" />} />
        <Route path="/employees" element={<Employees title="Управление сотрудниками" />} />
        <Route path="/reports" element={<Reports title="Отчеты" />} />
        <Route path="/settings" element={<Settings title="Настройки" />} />
      </Route>
    </Routes>
  );
}

export default App;