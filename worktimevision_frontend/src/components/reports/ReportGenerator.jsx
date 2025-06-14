import React, { useState } from 'react';
import Button from '../common/Button';
import './ReportGenerator.css';

const ReportGenerator = ({ onClose }) => {
  const [reportType, setReportType] = useState('daily');
  const [startDate, setStartDate] = useState('');
  const [endDate, setEndDate] = useState('');
  const [employeeIds, setEmployeeIds] = useState([]);
  const [format, setFormat] = useState('pdf');

  const handleSubmit = (e) => {
    e.preventDefault();
    // Здесь будет вызов API для генерации отчета
    console.log('Генерация отчета', {
      reportType,
      startDate,
      endDate,
      employeeIds,
      format
    });
    onClose();
  };

  return (
    <div className="modal-overlay">
      <div className="modal-content">
        <h2>Создать отчет</h2>
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Тип отчета</label>
            <select 
              value={reportType} 
              onChange={(e) => setReportType(e.target.value)}
            >
              <option value="daily">Ежедневный</option>
              <option value="weekly">Еженедельный</option>
              <option value="monthly">Ежемесячный</option>
            </select>
          </div>
          
          <div className="form-group">
            <label>Начальная дата</label>
            <input
              type="date"
              value={startDate}
              onChange={(e) => setStartDate(e.target.value)}
              required
            />
          </div>
          
          <div className="form-group">
            <label>Конечная дата</label>
            <input
              type="date"
              value={endDate}
              onChange={(e) => setEndDate(e.target.value)}
              required
            />
          </div>
          
          <div className="form-group">
            <label>Формат</label>
            <div className="radio-group">
              <label>
                <input
                  type="radio"
                  value="pdf"
                  checked={format === 'pdf'}
                  onChange={() => setFormat('pdf')}
                />
                PDF
              </label>
              <label>
                <input
                  type="radio"
                  value="csv"
                  checked={format === 'csv'}
                  onChange={() => setFormat('csv')}
                />
                CSV
              </label>
            </div>
          </div>
          
          <div className="form-actions">
            <Button type="button" variant="secondary" onClick={onClose}>
              Отмена
            </Button>
            <Button type="submit" variant="primary">
              Сгенерировать
            </Button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default ReportGenerator;