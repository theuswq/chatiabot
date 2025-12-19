"""Repositório para operações de chat."""
from typing import List, Optional
from datetime import datetime
from src.database.database import Database
from src.models.ChatContext import ChatContext, ChatMessage
from src.utils.logger import logger


class ChatRepository:
    """Repositório para gerenciar contextos de chat."""
    
    def __init__(self, database: Database):
        """Inicializa o repositório."""
        self.db = database
    
    async def get_channel_context(self, channel_id: int) -> Optional[ChatContext]:
        """Busca o contexto de um canal."""
        async with self.db.connection.cursor() as cursor:
            # Busca informações do canal
            await cursor.execute(
                "SELECT * FROM channels WHERE channel_id = ?",
                (channel_id,)
            )
            channel_row = await cursor.fetchone()
            
            if not channel_row:
                return None
            
            # Busca histórico de mensagens
            await cursor.execute(
                "SELECT role, content, timestamp FROM chat_history WHERE channel_id = ? ORDER BY timestamp ASC",
                (channel_id,)
            )
            history_rows = await cursor.fetchall()
            
            # Constrói o contexto
            context = ChatContext(
                channel_id=channel_id,
                is_active=bool(channel_row["is_active"]),
                system_prompt=channel_row["system_prompt"]
            )
            
            for row in history_rows:
                context.messages.append(
                    ChatMessage(
                        role=row["role"],
                        content=row["content"],
                        timestamp=datetime.fromisoformat(row["timestamp"])
                    )
                )
            
            context.last_updated = datetime.fromisoformat(channel_row["updated_at"])
            return context
    
    async def save_channel_context(self, context: ChatContext):
        """Salva o contexto de um canal."""
        async with self.db.connection.cursor() as cursor:
            now = datetime.now().isoformat()
            
            # Salva/atualiza informações do canal
            await cursor.execute("""
                INSERT INTO channels (channel_id, is_active, system_prompt, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(channel_id) DO UPDATE SET
                    is_active = excluded.is_active,
                    system_prompt = excluded.system_prompt,
                    updated_at = excluded.updated_at
            """, (
                context.channel_id,
                1 if context.is_active else 0,
                context.system_prompt,
                now,
                now
            ))
            
            # Limpa histórico antigo
            await cursor.execute(
                "DELETE FROM chat_history WHERE channel_id = ?",
                (context.channel_id,)
            )
            
            # Salva novo histórico
            for message in context.messages:
                await cursor.execute("""
                    INSERT INTO chat_history (channel_id, role, content, timestamp)
                    VALUES (?, ?, ?, ?)
                """, (
                    context.channel_id,
                    message.role,
                    message.content,
                    message.timestamp.isoformat()
                ))
            
            await self.db.connection.commit()
            logger.debug(f"Contexto do canal {context.channel_id} salvo")
    
    async def add_channel(self, channel_id: int, system_prompt: str = "Você é um assistente útil e amigável no Discord."):
        """Adiciona um novo canal ativo."""
        context = ChatContext(
            channel_id=channel_id,
            is_active=True,
            system_prompt=system_prompt
        )
        await self.save_channel_context(context)
        logger.info(f"Canal {channel_id} adicionado")
    
    async def remove_channel(self, channel_id: int):
        """Remove um canal (desativa)."""
        context = await self.get_channel_context(channel_id)
        if context:
            context.is_active = False
            await self.save_channel_context(context)
            logger.info(f"Canal {channel_id} removido")
    
    async def update_system_prompt(self, channel_id: int, prompt: str):
        """Atualiza o prompt do sistema de um canal."""
        context = await self.get_channel_context(channel_id)
        if context:
            context.system_prompt = prompt
            await self.save_channel_context(context)
            logger.info(f"Prompt do canal {channel_id} atualizado")
    
    async def clear_channel_history(self, channel_id: int):
        """Limpa o histórico de um canal."""
        async with self.db.connection.cursor() as cursor:
            await cursor.execute(
                "DELETE FROM chat_history WHERE channel_id = ?",
                (channel_id,)
            )
            await self.db.connection.commit()
            logger.info(f"Histórico do canal {channel_id} limpo")
    
    async def get_active_channels(self) -> List[int]:
        """Retorna lista de IDs de canais ativos."""
        async with self.db.connection.cursor() as cursor:
            await cursor.execute(
                "SELECT channel_id FROM channels WHERE is_active = 1"
            )
            rows = await cursor.fetchall()
            return [row["channel_id"] for row in rows]
    
    async def is_channel_active(self, channel_id: int) -> bool:
        """Verifica se um canal está ativo."""
        context = await self.get_channel_context(channel_id)
        return context.is_active if context else False

