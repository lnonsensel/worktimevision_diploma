import React, { useState, useEffect } from 'react';
import Button from '../common/Button';
import './CameraForm.css';

const CameraForm = ({ onClose, onSubmit, initialData }) => {
  const [formData, setFormData] = useState({
    name: '',
    rtsp_url: '',
    processing_fps: 5,
    is_active: true
  });
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [error, setError] = useState('');

  // Заполнение формы данными при редактировании
  useEffect(() => {
    if (initialData) {
      setFormData({
        name: initialData.name,
        rtsp_url: initialData.rtsp_url,
        processing_fps: initialData.processing_fps,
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
        setError(`Не удалось ${initialData ? 'обновить' : 'создать'} камеру. Проверьте данные.`);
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
        <h2>{initialData ? 'Редактировать камеру' : 'Добавить камеру'}</h2>
        {error && <div className="error-message">{error}</div>}
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Название камеры</label>
            <input
              type="text"
              name="name"
              value={formData.name}
              onChange={handleChange}
              required
              disabled={isSubmitting}
            />
          </div>
          
          <div className="form-group">
            <label>RTSP URL</label>
            <input
              type="text"
              name="rtsp_url"
              value={formData.rtsp_url}
              onChange={handleChange}
              required
              disabled={isSubmitting}
              placeholder="rtsp://username:password@ip:port/stream"
            />
          </div>
          
          <div className="form-group">
            <label>Частота обработки (FPS)</label>
            <input
              type="number"
              name="processing_fps"
              min="1"
              max="10"
              value={formData.processing_fps}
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
              Активна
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

export default CameraForm;