"""Gerenciamento do banco de dados."""
import aiosqlite
import json
from pathlib import Path
from typing import Optional
from src.utils.config import Config
from src.utils.logger import logger


class Database:
    """Gerencia a conexão e operações do banco de dados."""
    
    def __init__(self, db_path: Optional[str] = None):
        """Inicializa o banco de dados."""
        self.db_path = db_path or Config.DATABASE_PATH
        self._connection: Optional[aiosqlite.Connection] = None
    
    async def connect(self):
        """Conecta ao banco de dados e cria as tabelas."""
        # Cria o diretório se não existir
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        
        self._connection = await aiosqlite.connect(self.db_path)
        self._connection.row_factory = aiosqlite.Row
        await self._create_tables()
        logger.info(f"Conectado ao banco de dados: {self.db_path}")
    
    async def disconnect(self):
        """Desconecta do banco de dados."""
        if self._connection:
            await self._connection.close()
            logger.info("Desconectado do banco de dados")
    
    async def _create_tables(self):
        """Cria as tabelas necessárias."""
        async with self._connection.cursor() as cursor:
            await cursor.execute("""
                CREATE TABLE IF NOT EXISTS channels (
                    channel_id INTEGER PRIMARY KEY,
                    is_active INTEGER NOT NULL DEFAULT 1,
                    system_prompt TEXT NOT NULL DEFAULT 'Você é um assistente útil e amigável no Discord.',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
            """)
            
            await cursor.execute("""
                CREATE TABLE IF NOT EXISTS chat_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    channel_id INTEGER NOT NULL,
                    role TEXT NOT NULL,
                    content TEXT NOT NULL,
                    timestamp TEXT NOT NULL,
                    FOREIGN KEY (channel_id) REFERENCES channels(channel_id)
                )
            """)
            
            await self._connection.commit()
            logger.info("Tabelas criadas/verificadas com sucesso")
    
    @property
    def connection(self) -> aiosqlite.Connection:
        """Retorna a conexão do banco de dados."""
        if not self._connection:
            raise RuntimeError("Banco de dados não conectado. Chame connect() primeiro.")
        return self._connection

