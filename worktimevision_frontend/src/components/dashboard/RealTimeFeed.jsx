import React, { useEffect, useRef } from 'react';
import './RealTimeFeed.css';
import { API_BASE } from '../../api';

const RealTimeFeed = ({ cameraId }) => {
  const imgRef = useRef(null);

  useEffect(() => {
    if (cameraId && imgRef.current) {
      // Формируем URL для потокового видео
      imgRef.current.src = `/api/v1/inference/${cameraId}`;
    }

    return () => {
      if (imgRef.current) {
        imgRef.current.src = '';
      }
    };
  }, [cameraId]);

  return (
    <div className="feed-container">
      <img 
        ref={imgRef} 
        alt="Видеопоток с камеры" 
        className="video-feed"
        onError={(e) => {
          console.error('Ошибка загрузки видео', e);
          // Можно добавить обработку ошибок
        }}
      />
    </div>
  );
};

export default RealTimeFeed;