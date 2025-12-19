"""Serviço de gerenciamento de chat."""
from typing import Optional
from src.ai.provider import AIProvider
from src.database.chat_repository import ChatRepository
from src.models.ChatContext import ChatContext
from src.utils.config import Config
from src.utils.logger import logger


class ChatService:
    """Serviço principal para gerenciar conversas com IA."""
    
    def __init__(self, ai_provider: AIProvider, chat_repository: ChatRepository):
        """Inicializa o serviço."""
        self.ai_provider = ai_provider
        self.repository = chat_repository
    
    async def get_or_create_context(self, channel_id: int) -> ChatContext:
        """Obtém ou cria um contexto para o canal."""
        context = await self.repository.get_channel_context(channel_id)
        if not context:
            context = ChatContext(channel_id=channel_id, is_active=False)
        return context
    
    async def add_channel(self, channel_id: int, system_prompt: Optional[str] = None):
        """Adiciona um canal para receber respostas da IA."""
        if system_prompt:
            await self.repository.add_channel(channel_id, system_prompt)
        else:
            await self.repository.add_channel(channel_id)
        logger.info(f"Canal {channel_id} ativado para IA")
    
    async def remove_channel(self, channel_id: int):
        """Remove um canal (desativa a IA)."""
        await self.repository.remove_channel(channel_id)
        logger.info(f"Canal {channel_id} desativado da IA")
    
    async def is_channel_active(self, channel_id: int) -> bool:
        """Verifica se um canal está ativo."""
        return await self.repository.is_channel_active(channel_id)
    
    async def get_active_channels(self) -> list[int]:
        """Retorna lista de canais ativos."""
        return await self.repository.get_active_channels()
    
    async def update_system_prompt(self, channel_id: int, prompt: str):
        """Atualiza o prompt do sistema."""
        await self.repository.update_system_prompt(channel_id, prompt)
        logger.info(f"Prompt do canal {channel_id} atualizado")
    
    async def clear_history(self, channel_id: int):
        """Limpa o histórico de um canal."""
        await self.repository.clear_channel_history(channel_id)
        logger.info(f"Histórico do canal {channel_id} limpo")
    
    async def process_message(self, channel_id: int, user_message: str) -> Optional[str]:
        """
        Processa uma mensagem do usuário e retorna a resposta da IA.
        
        Args:
            channel_id: ID do canal
            user_message: Mensagem do usuário
        
        Returns:
            Resposta da IA ou None se o canal não estiver ativo
        """
        # Verifica se o canal está ativo
        if not await self.is_channel_active(channel_id):
            return None
        
        # Obtém o contexto
        context = await self.get_or_create_context(channel_id)
        
        # Adiciona a mensagem do usuário ao histórico
        context.add_message("user", user_message)
        
        try:
            # Gera resposta da IA
            messages = context.get_messages_for_ai(Config.MAX_HISTORY_SIZE)
            response = await self.ai_provider.generate_response(messages)
            
            # Adiciona resposta ao histórico
            context.add_message("assistant", response)
            
            # Salva o contexto atualizado
            await self.repository.save_channel_context(context)
            
            return response
        
        except Exception as e:
            logger.error(f"Erro ao processar mensagem: {str(e)}", exc_info=True)
            # Remove a mensagem do usuário do contexto em caso de erro
            if context.messages and context.messages[-1].role == "user":
                context.messages.pop()
            raise

