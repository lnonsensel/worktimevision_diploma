import React from 'react';
import './KpiCard.css';

const KpiCard = ({ title, value, unit, trend }) => {
  const getTrendIcon = () => {
    if (trend === 'up') return '↑';
    if (trend === 'down') return '↓';
    return '';
  };

  const getTrendClass = () => {
    if (trend === 'up') return 'positive';
    if (trend === 'down') return 'negative';
    return '';
  };

  return (
    <div className="kpi-card">
      <div className="kpi-header">{title}</div>
      <div className="kpi-value">
        {value.toFixed(1)}
        <span className="kpi-unit">{unit}</span>
      </div>
      {trend && (
        <div className={`kpi-trend ${getTrendClass()}`}>
          {getTrendIcon()}
        </div>
      )}
    </div>
  );
};

export default KpiCard;