import React, { useEffect, useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { getEmployeeActivity } from '../api/employees';
import { getCameras } from '../api/cameras';
import Layout from '../components/common/Layout';
import KpiCard from '../components/dashboard/KpiCard';
import ActivityChart from '../components/dashboard/ActivityChart';
import RealTimeFeed from '../components/dashboard/RealTimeFeed';
import CameraSelector from '../components/common/CameraSelector';

const Dashboard = ({title}) => {
  const { user } = useAuth();
  const [activityData, setActivityData] = useState(null);
  const [cameras, setCameras] = useState([]);
  const [selectedCamera, setSelectedCamera] = useState(null);
  const [loading, setLoading] = useState(true);
  const [camerasLoading, setCamerasLoading] = useState(true);

  useEffect(() => {
    let isMounted = true;
    
    const fetchData = async () => {
      try {
        const [activity, cameras] = await Promise.all([
          getEmployeeActivity(1, 'daily'),
          getCameras()
        ]);
        
        if (isMounted) {
          setActivityData(activity);
          setCameras(cameras);
          if (cameras.length > 0) {
            setSelectedCamera(cameras[0].id);
          }
          setCamerasLoading(false);
        }
      } catch (error) {
        console.error('Ошибка загрузки данных:', error);
        if (isMounted) {
          setCamerasLoading(false);
        }
      } finally {
        if (isMounted) {
          setLoading(false);
        }
      }
    };

    fetchData();
    
    return () => {
      isMounted = false;
    };
  }, []);

  const handleCameraChange = (cameraId) => {
    setSelectedCamera(cameraId);
  };

  if (loading) {
    return <div className="loading-screen">Загрузка данных...</div>;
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
          <div className="camera-section">
            <CameraSelector 
              cameras={cameras} 
              selectedCamera={selectedCamera}
              onSelect={handleCameraChange} 
              isLoading={camerasLoading}
            />
            {selectedCamera ? (
              <RealTimeFeed key={selectedCamera} cameraId={selectedCamera} />
            ) : (
              <div className="no-camera-selected">
                <p>Выберите камеру для просмотра потока</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </>
  );
};

export default Dashboard;