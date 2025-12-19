"""Cliente principal do bot Discord."""
import discord
from discord.ext import commands
from typing import Optional
from src.utils.config import Config
from src.utils.logger import logger
from src.services.ChatService import ChatService


class ChatIABot(commands.Bot):
    """Bot principal do ChatIA."""
    
    def __init__(self):
        """Inicializa o bot."""
        intents = discord.Intents.default()
        intents.message_content = True
        intents.guilds = True
        
        super().__init__(
            command_prefix="!",
            intents=intents,
            help_command=None
        )
        
        self.chat_service: Optional[ChatService] = None
    
    async def setup_hook(self):
        """Configuração inicial do bot."""
        # Carrega comandos e eventos como cogs
        try:
            from src.bot.commands.chatia import setup as setup_commands
            from src.bot.events.on_message import setup as setup_events
            
            await setup_commands(self)
            await setup_events(self)
            logger.info("Comandos e eventos carregados com sucesso")
        except Exception as e:
            logger.error(f"Erro ao carregar comandos/eventos: {str(e)}", exc_info=True)
    
    async def on_ready(self):
        """Evento quando o bot está pronto."""
        logger.info(f"Bot conectado como {self.user}")
        logger.info(f"ID: {self.user.id}")
        logger.info(f"Conectado em {len(self.guilds)} servidor(es)")
        
        # Sincroniza comandos slash
        try:
            synced = await self.tree.sync()
            logger.info(f"{len(synced)} comando(s) slash sincronizado(s)")
        except Exception as e:
            logger.error(f"Erro ao sincronizar comandos: {str(e)}", exc_info=True)
    
    def set_chat_service(self, chat_service: ChatService):
        """Define o serviço de chat."""
        self.chat_service = chat_service

