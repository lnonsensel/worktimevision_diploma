import React, { useState, useEffect } from 'react';
import Button from '../common/Button';
import './EmployeeForm.css';

const EmployeeForm = ({ onClose, onSubmit, initialData }) => {
  const [formData, setFormData] = useState({
    full_name: '',
    department: '',
    position: '',
    is_active: true
  });
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [error, setError] = useState('');

  // Заполнение формы данными при редактировании
  useEffect(() => {
    if (initialData) {
      setFormData({
        full_name: initialData.full_name,
        department: initialData.department,
        position: initialData.position || '',
        is_active: initialData.is_active
      });
    }
  }, [initialData]);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : value
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsSubmitting(true);
    setError('');
    
    try {
      const success = await onSubmit(formData);
      if (!success) {
        setError(`Не удалось ${initialData ? 'обновить' : 'создать'} сотрудника. Проверьте данные.`);
      }
    } catch (err) {
      console.error('Ошибка:', err);
      setError('Произошла ошибка при сохранении');
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="modal-overlay">
      <div className="modal-content">
        <h2>{initialData ? 'Редактировать сотрудника' : 'Добавить сотрудника'}</h2>
        {error && <div className="error-message">{error}</div>}
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>ФИО</label>
            <input
              type="text"
              name="full_name"
              value={formData.full_name}
              onChange={handleChange}
              required
              disabled={isSubmitting}
            />
          </div>
          
          <div className="form-group">
            <label>Отдел</label>
            <input
              type="text"
              name="department"
              value={formData.department}
              onChange={handleChange}
              required
              disabled={isSubmitting}
            />
          </div>
          
          <div className="form-group">
            <label>Должность</label>
            <input
              type="text"
              name="position"
              value={formData.position}
              onChange={handleChange}
              disabled={isSubmitting}
            />
          </div>

          <div className="form-group">
            <label>
              <input
                type="checkbox"
                name="is_active"
                checked={formData.is_active}
                onChange={handleChange}
                disabled={isSubmitting}
              />
              Активен
            </label>
          </div>
          
          <div className="form-actions">
            <Button 
              type="button" 
              variant="secondary" 
              onClick={onClose}
              disabled={isSubmitting}
            >
              Отмена
            </Button>
            <Button 
              type="submit" 
              variant="primary"
              disabled={isSubmitting}
            >
              {isSubmitting ? 'Сохранение...' : 'Сохранить'}
            </Button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default EmployeeForm;