import React, { useState, useEffect } from 'react';
import { getCameras, createCamera, updateCamera, deleteCamera } from '../api/cameras';
// import Layout from '../components/common/Layout';
import Button from '../components/common/Button';
import CameraForm from '../components/settings/CameraForm';

const Cameras = ({title}) => {
  const [cameras, setCameras] = useState([]);
  const [showForm, setShowForm] = useState(false);
  const [currentCamera, setCurrentCamera] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  // Загрузка списка камер
  const fetchCameras = async () => {
    setIsLoading(true);
    try {
      const data = await getCameras();
      setCameras(data);
      setError(null);
    } catch (err) {
      console.error('Ошибка загрузки камер:', err);
      setError('Не удалось загрузить список камер');
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    fetchCameras();
  }, []);

  // Обработка создания/обновления камеры
  const handleSubmitCamera = async (cameraData) => {
    try {
      setIsLoading(true);
      let updatedCameras;
      
      if (currentCamera) {
        // Редактирование существующей камеры
        const updatedCamera = await updateCamera(currentCamera.id, cameraData);
        updatedCameras = cameras.map(cam => 
          cam.id === currentCamera.id ? updatedCamera : cam
        );
      } else {
        // Создание новой камеры
        const newCamera = await createCamera(cameraData);
        updatedCameras = [...cameras, newCamera];
      }
      
      setCameras(updatedCameras);
      setShowForm(false);
      setCurrentCamera(null);
      setError(null);
      return true;
    } catch (err) {
      console.error('Ошибка сохранения камеры:', err);
      setError(`Не удалось ${currentCamera ? 'обновить' : 'создать'} камеру`);
      return false;
    } finally {
      setIsLoading(false);
    }
  };

  // Удаление камеры
  const handleDeleteCamera = async (id) => {
    if (!window.confirm('Вы уверены, что хотите удалить камеру?')) return;
    
    try {
      setIsLoading(true);
      await deleteCamera(id);
      setCameras(cameras.filter(camera => camera.id !== id));
      setError(null);
    } catch (err) {
      console.error('Ошибка удаления камеры:', err);
      setError('Не удалось удалить камеру');
    } finally {
      setIsLoading(false);
    }
  };


  const handleEditCamera = (camera) => {
    setCurrentCamera(camera);
    setShowForm(true);
  };


  const handleAddCamera = () => {
    setCurrentCamera(null);
    setShowForm(true);
  };

  return (
    <>
      <div className="section-header">
        <h2>Список камер</h2>
        <Button 
          variant="primary" 
          onClick={handleAddCamera}
          disabled={isLoading}
        >
          Добавить камеру
        </Button>
      </div>

      {error && <div className="error-message">{error}</div>}

      {showForm && (
        <CameraForm 
          onClose={() => {
            setShowForm(false);
            setCurrentCamera(null);
          }}
          onSubmit={handleSubmitCamera}
          initialData={currentCamera}
        />
      )}

      {isLoading && !showForm ? (
        <div>Загрузка данных...</div>
      ) : cameras.length === 0 ? (
        <p>Нет доступных камер</p>
      ) : (
        <div className="cameras-list">
          {cameras.map(camera => (
            <div key={camera.id} className="camera-card">
              <h3>{camera.name}</h3>
              <p>{camera.rtsp_url}</p>
              <div className="camera-status">
                Статус: {camera.is_active ? 'Активна' : 'Неактивна'}
              </div>
              <div className="camera-actions">
                <Button 
                  variant="secondary" 
                  size="small"
                  onClick={() => handleEditCamera(camera)}
                  disabled={isLoading}
                >
                  Редактировать
                </Button>
                <Button 
                  variant="danger" 
                  size="small"
                  onClick={() => handleDeleteCamera(camera.id)}
                  disabled={isLoading}
                >
                  Удалить
                </Button>
              </div>
            </div>
          ))}
        </div>
      )}
    </>
  );
};
// Layout
export default Cameras;