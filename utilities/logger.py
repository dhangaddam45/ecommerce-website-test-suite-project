import logging
import os
from config.settings import LOG_LEVEL, LOG_DIR

class Logger:
    """Logger utility for test logging"""
    
    @staticmethod
    def setup_logger(name):
        """Setup logger for a test module"""
        os.makedirs(LOG_DIR, exist_ok=True)
        
        logger = logging.getLogger(name)
        logger.setLevel(LOG_LEVEL)
        
        # File handler
        file_handler = logging.FileHandler(os.path.join(LOG_DIR, f'{name}.log'))
        file_handler.setLevel(LOG_LEVEL)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(LOG_LEVEL)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
        return logger
