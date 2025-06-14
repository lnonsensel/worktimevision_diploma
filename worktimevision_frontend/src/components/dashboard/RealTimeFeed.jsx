import React, { useState, useEffect } from 'react';
import './RealTimeFeed.css';

const RealTimeFeed = () => {
  const [activities, setActivities] = useState([]);
  
  // Заглушка для реальных данных
  useEffect(() => {
    const mockData = [
      { id: 1, employee: 'Иванов И.И.', activity: 'Работа за ПК', time: '10:15:23', camera: 'Кабинет 301' },
      { id: 2, employee: 'Петров П.П.', activity: 'Совещание', time: '10:17:45', camera: 'Переговорная 2' },
      { id: 3, employee: 'Сидорова А.В.', activity: 'Работа с документами', time: '10:20:11', camera: 'Кабинет 205' },
      { id: 4, employee: 'Иванов И.И.', activity: 'Перерыв', time: '10:30:05', camera: 'Кухня' },
    ];
    
    setActivities(mockData);
    
    // В реальной системе здесь будет WebSocket соединение
    const interval = setInterval(() => {
      if (activities.length > 10) {
        setActivities(prev => [prev[0]]);
      } else {
        const newActivity = {
          id: activities.length + 1,
          employee: ['Иванов И.И.', 'Петров П.П.', 'Сидорова А.В.'][Math.floor(Math.random() * 3)],
          activity: ['Работа за ПК', 'Совещание', 'Работа с документами', 'Перерыв'][Math.floor(Math.random() * 4)],
          time: new Date().toLocaleTimeString(),
          camera: ['Кабинет 301', 'Кабинет 205', 'Переговорная 2', 'Кухня'][Math.floor(Math.random() * 4)]
        };
        setActivities(prev => [newActivity, ...prev]);
      }
    }, 5000);
    
    return () => clearInterval(interval);
  }, [activities.length]);

  return (
    <div className="real-time-feed">
      <h3>Активность в реальном времени</h3>
      <div className="feed-container">
        {activities.map(activity => (
          <div key={activity.id} className="feed-item">
            <div className="feed-time">{activity.time}</div>
            <div className="feed-content">
              <div className="feed-employee">{activity.employee}</div>
              <div className="feed-activity">{activity.activity}</div>
              <div className="feed-camera">{activity.camera}</div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default RealTimeFeed;