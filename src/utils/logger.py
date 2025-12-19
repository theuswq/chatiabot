"""Sistema de logging do bot."""
import logging
import sys
from typing import Optional


class Logger:
    """Gerencia os logs do bot."""
    
    _instance: Optional['Logger'] = None
    _logger: Optional[logging.Logger] = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if self._logger is None:
            self._setup_logger()
    
    def _setup_logger(self):
        """Configura o logger."""
        self._logger = logging.getLogger("ChatIABot")
        self._logger.setLevel(logging.INFO)
        
        # Formato das mensagens
        formatter = logging.Formatter(
            '[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        # Handler para console
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(formatter)
        
        self._logger.addHandler(console_handler)
    
    @property
    def logger(self) -> logging.Logger:
        """Retorna o logger configurado."""
        return self._logger
    
    def info(self, message: str):
        """Log de informação."""
        self.logger.info(message)
    
    def error(self, message: str, exc_info: bool = False):
        """Log de erro."""
        self.logger.error(message, exc_info=exc_info)
    
    def warning(self, message: str):
        """Log de aviso."""
        self.logger.warning(message)
    
    def debug(self, message: str):
        """Log de debug."""
        self.logger.debug(message)


# Instância global
logger = Logger()

