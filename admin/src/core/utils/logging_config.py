import logging
import os
from logging.handlers import RotatingFileHandler


def setup_logging(app):
    """
    Configura el sistema de logging para la aplicación Flask
    """
    # Obtener configuración desde la app
    log_level = app.config.get('LOG_LEVEL', logging.INFO)
    log_format = app.config.get('LOG_FORMAT', '%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    log_file = app.config.get('LOG_FILE', 'app.log')
    
    # Configurar el formatter
    formatter = logging.Formatter(log_format)
    
    # Configurar handler para archivo con rotación
    file_handler = RotatingFileHandler(
        log_file, 
        maxBytes=10*1024*1024,  # 10MB
        backupCount=5
    )
    file_handler.setFormatter(formatter)
    file_handler.setLevel(log_level)
    
    # Configurar handler para consola
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.setLevel(log_level)
    
    # Configurar el logger de la aplicación
    app.logger.setLevel(log_level)
    app.logger.addHandler(file_handler)
    app.logger.addHandler(console_handler)
    
    # Configurar el logger raíz para capturar logs de otras librerías
    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)
    
    # Evitar duplicar handlers si ya existen
    if not root_logger.handlers:
        root_logger.addHandler(file_handler)
        root_logger.addHandler(console_handler)
    
    # Configurar loggers específicos para reducir ruido
    logging.getLogger('werkzeug').setLevel(logging.WARNING)
    logging.getLogger('urllib3').setLevel(logging.WARNING)
    
    app.logger.info("Sistema de logging configurado correctamente")


def get_logger(name):
    """
    Obtiene un logger configurado para un módulo específico
    """
    return logging.getLogger(name)
