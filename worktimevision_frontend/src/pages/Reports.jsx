import React, { useState } from 'react';
// import Layout from '../components/common/Layout';
import Button from '../components/common/Button';
import Heatmap from '../components/reports/Heatmap';
import ReportGenerator from '../components/reports/ReportGenerator';

const Reports = ({title}) => {
  const [activeTab, setActiveTab] = useState('heatmap');
  const [showGenerator, setShowGenerator] = useState(false);

  // Заглушка данных для тепловой карты
  const heatmapData = [
    { x: 100, y: 200, duration: 120, activity: "working" },
    { x: 300, y: 150, duration: 90, activity: "meeting" },
    { x: 200, y: 300, duration: 60, activity: "break" },
  ];

  return (
    <>
      <div className="section-header">
        <h2>Аналитика рабочего времени</h2>
        <Button variant="primary" onClick={() => setShowGenerator(true)}>
          Создать отчет
        </Button>
      </div>

      <div className="tabs">
        <button 
          className={`tab ${activeTab === 'heatmap' ? 'active' : ''}`}
          onClick={() => setActiveTab('heatmap')}
        >
          Тепловая карта
        </button>
        <button 
          className={`tab ${activeTab === 'kpi' ? 'active' : ''}`}
          onClick={() => setActiveTab('kpi')}
        >
          Показатели эффективности
        </button>
        <button 
          className={`tab ${activeTab === 'history' ? 'active' : ''}`}
          onClick={() => setActiveTab('history')}
        >
          История отчетов
        </button>
      </div>

      <div className="tab-content">
        {activeTab === 'heatmap' && (
          <Heatmap data={heatmapData} />
        )}
        {activeTab === 'kpi' && (
          <div>Графики KPI будут здесь</div>
        )}
        {activeTab === 'history' && (
          <div>История отчетов будет здесь</div>
        )}
      </div>

      {showGenerator && (
        <ReportGenerator onClose={() => setShowGenerator(false)} />
      )}
    </>
  );
};

export default Reports;