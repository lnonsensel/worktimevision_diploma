import React from 'react';
import './CameraSelector.css';

const CameraSelector = ({ cameras, selectedCamera, onSelect, isLoading }) => {
  if (isLoading) {
    return <div className="loading-cameras">Загрузка камер...</div>;
  }

  if (!cameras || cameras.length === 0) {
    return <div className="no-cameras">Нет доступных камер</div>;
  }

  return (
    <div className="camera-selector-container">
      <label htmlFor="camera-select">Выберите камеру:</label>
      <select
        id="camera-select"
        value={selectedCamera || ''}
        onChange={(e) => onSelect(Number(e.target.value))}
        className="camera-selector"
        disabled={isLoading}
      >
        {cameras.map(camera => (
          <option key={camera.id} value={camera.id}>
            {camera.name} ({camera.location})
          </option>
        ))}
      </select>
    </div>
  );
};

export default CameraSelector;