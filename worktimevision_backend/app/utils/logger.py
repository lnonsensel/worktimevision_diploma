# app/utils/logger.py - Настройка логгера
import logging

def setup_logger(name):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Консольный обработчик
    ch = logging.StreamHandler()
    ch.setFormatter(formatter)
    logger.addHandler(ch)
    
    # Файловый обработчик (в реальной системе - ротация логов)
    fh = logging.FileHandler("worktimevision.log")
    fh.setFormatter(formatter)
    logger.addHandler(fh)
    
    return logger