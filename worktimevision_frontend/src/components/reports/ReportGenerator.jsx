import React, { useState, useEffect } from 'react';
import Button from '../common/Button';
import './ReportGenerator.css';
import { generateReport, downloadReport } from '../../api/reports';
import { getEmployees } from '../../api/employees';
import EmployeeMultiSelect from '../common/EmployeeMultiSelect';

const ReportGenerator = ({ onClose }) => {
  const [reportType, setReportType] = useState('daily');
  const [startDate, setStartDate] = useState('');
  const [endDate, setEndDate] = useState('');
  const [employeeIds, setEmployeeIds] = useState([]);
  const [format, setFormat] = useState('pdf');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [employees, setEmployees] = useState([]);

  useEffect(() => {
    // Загружаем список сотрудников для выбора
    const fetchEmployees = async () => {
      try {
        const data = await getEmployees();
        setEmployees(data);
      } catch (err) {
        setEmployees([]);
      }
    };
    fetchEmployees();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    if (!startDate || !endDate || employeeIds.length === 0) {
      setError('Пожалуйста, выберите сотрудников и даты.');
      setLoading(false);
      return;
    }
    try {
      const requestData = {
        employee_ids: employeeIds,
        start_date: new Date(startDate),
        end_date: new Date(endDate),
        report_format: format,
      };
      const res = await generateReport(format, requestData);
      if (res && res.download_url) {
        const blob = await downloadReport(res.download_url);
        const url = window.URL.createObjectURL(new Blob([blob], { type: 'application/pdf' }));
        const link = document.createElement('a');
        link.href = url;
        link.setAttribute('download', res.filename || 'report.pdf');
        document.body.appendChild(link);
        link.click();
        link.parentNode.removeChild(link);
      } else {
        setError('Ошибка генерации отчёта.');
      }
      setLoading(false);
      onClose();
    } catch (err) {
      setError('Ошибка генерации или скачивания отчёта.');
      setLoading(false);
    }
  };

  const handleEmployeeChange = (e) => {
    const options = e.target.options;
    const selected = [];
    for (let i = 0; i < options.length; i++) {
      if (options[i].selected) {
        selected.push(Number(options[i].value));
      }
    }
    setEmployeeIds(selected);
  };

  return (
    <div className="modal-overlay">
      <div className="modal-content">
        <h2>Создать отчет</h2>
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Сотрудники</label>
            <EmployeeMultiSelect
              employees={employees}
              value={employeeIds}
              onChange={setEmployeeIds}
              placeholder="Выберите одного или нескольких сотрудников"
            />
            <small>Выберите одного или нескольких сотрудников</small>
          </div>

          <div className="form-group">
            <label>Тип отчета</label>
            <select 
              value={reportType} 
              onChange={e => setReportType(e.target.value)}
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
              onChange={e => setStartDate(e.target.value)}
              required
            />
          </div>

          <div className="form-group">
            <label>Конечная дата</label>
            <input
              type="date"
              value={endDate}
              onChange={e => setEndDate(e.target.value)}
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

          {error && <div className="error-message">{error}</div>}
          {loading && <div>Генерация отчёта...</div>}

          <div className="form-actions">
            <Button type="button" variant="secondary" onClick={onClose}>
              Отмена
            </Button>
            <Button type="submit" variant="primary" disabled={loading}>
              Сгенерировать
            </Button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default ReportGenerator;