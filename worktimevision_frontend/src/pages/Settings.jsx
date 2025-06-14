import React from 'react';
// import Layout from '../components/common/Layout';
import './Settings.css';

const Settings = ({title}) => {
  return (
    <>
      <div className="settings-grid">
        <div className="settings-section">
          <h3>Общие настройки</h3>
          <div className="setting-item">
            <label>Часовой пояс</label>
            <select>
              <option value="UTC+3">Москва (UTC+3)</option>
            </select>
          </div>
          <div className="setting-item">
            <label>Язык интерфейса</label>
            <select>
              <option value="ru">Русский</option>
              <option value="en">English</option>
            </select>
          </div>
        </div>

        <div className="settings-section">
          <h3>Настройки безопасности</h3>
          <div className="setting-item">
            <label>Требовать двухфакторную аутентификацию</label>
            <input type="checkbox" />
          </div>
          <div className="setting-item">
            <label>Автоматический выход после</label>
            <select>
              <option value="30">30 минут</option>
              <option value="60">1 час</option>
              <option value="120">2 часа</option>
            </select>
          </div>
        </div>

        <div className="settings-section">
          <h3>Уведомления</h3>
          <div className="setting-item">
            <label>Email-уведомления</label>
            <input type="checkbox" defaultChecked />
          </div>
          <div className="setting-item">
            <label>Push-уведомления</label>
            <input type="checkbox" />
          </div>
        </div>
      </div>
    </>
  );
};

export default Settings;