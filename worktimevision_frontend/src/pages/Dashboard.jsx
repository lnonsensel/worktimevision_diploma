import React, { useEffect, useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { getEmployeeActivity } from '../api/employees';
import Layout from '../components/common/Layout';
import KpiCard from '../components/dashboard/KpiCard';
import ActivityChart from '../components/dashboard/ActivityChart';
import RealTimeFeed from '../components/dashboard/RealTimeFeed';

const Dashboard = ({title}) => {
  const { user } = useAuth();
  const [activityData, setActivityData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        // В реальной системе здесь будет ID текущего пользователя
        const data = await getEmployeeActivity(1, 'daily');
        setActivityData(data);
      } catch (error) {
        console.error('Ошибка загрузки данных:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) {
    return <div>Загрузка данных...</div>;
  }

  return (
    <>
      <div className="dashboard-grid">
        <div className="dashboard-col">
          <KpiCard 
            title="Продуктивность" 
            value={activityData?.kpi * 100 || 0} 
            unit="%" 
            trend="up" 
          />
          
          <KpiCard 
            title="Рабочее время" 
            value={activityData?.productive_time || 0} 
            unit="ч" 
          />
          
          <KpiCard 
            title="Общее время" 
            value={activityData?.total_time || 0} 
            unit="ч" 
          />
        </div>
        
        <div className="dashboard-col wide">
          <ActivityChart data={activityData?.activities || []} />
        </div>
        
        <div className="dashboard-col">
          <RealTimeFeed />
        </div>
      </div>
    </>
  );
};

export default Dashboard;