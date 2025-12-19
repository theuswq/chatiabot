"""Configurações do bot."""
import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Gerencia as configurações do bot."""
    
    # Discord
    DISCORD_TOKEN: str = os.getenv("DISCORD_TOKEN", "")
    
    # IA
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    AI_MODEL: str = os.getenv("AI_MODEL", "gpt-3.5-turbo")
    AI_TEMPERATURE: float = float(os.getenv("AI_TEMPERATURE", "0.7"))
    AI_MAX_TOKENS: int = int(os.getenv("AI_MAX_TOKENS", "500"))
    
    # Histórico
    MAX_HISTORY_SIZE: int = int(os.getenv("MAX_HISTORY_SIZE", "10"))
    
    # Database
    DATABASE_PATH: str = os.getenv("DATABASE_PATH", "data/chatiabot.db")
    
    @classmethod
    def validate(cls) -> bool:
        """Valida se as configurações essenciais estão presentes."""
        if not cls.DISCORD_TOKEN:
            raise ValueError("DISCORD_TOKEN não configurado no .env")
        if not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY não configurado no .env")
        return True

