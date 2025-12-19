"""Ponto de entrada principal do bot."""
import asyncio
import sys
from pathlib import Path

# Adiciona o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent))

from src.bot.client import ChatIABot
from src.ai.openai_provider import OpenAIProvider
from src.database.database import Database
from src.database.chat_repository import ChatRepository
from src.services.ChatService import ChatService
from src.utils.config import Config
from src.utils.logger import logger


async def main():
    """Função principal."""
    try:
        # Valida configurações
        Config.validate()
        logger.info("Configurações validadas com sucesso")
        
        # Inicializa banco de dados
        database = Database()
        await database.connect()
        logger.info("Banco de dados inicializado")
        
        # Inicializa repositório
        repository = ChatRepository(database)
        logger.info("Repositório inicializado")
        
        # Inicializa provedor de IA
        ai_provider = OpenAIProvider()
        logger.info("Provedor de IA inicializado")
        
        # Verifica disponibilidade da IA
        if not await ai_provider.is_available():
            logger.warning("Provedor de IA pode não estar disponível")
        
        # Inicializa serviço de chat
        chat_service = ChatService(ai_provider, repository)
        logger.info("Serviço de chat inicializado")
        
        # Cria e configura o bot
        bot = ChatIABot()
        bot.set_chat_service(chat_service)
        
        # Salva referências para cleanup
        bot.database = database
        
        # Inicia o bot
        logger.info("Iniciando bot...")
        await bot.start(Config.DISCORD_TOKEN)
    
    except KeyboardInterrupt:
        logger.info("Bot interrompido pelo usuário")
    except Exception as e:
        logger.error(f"Erro fatal: {str(e)}", exc_info=True)
        sys.exit(1)
    finally:
        # Cleanup
        if 'database' in locals():
            await database.disconnect()
        logger.info("Bot finalizado")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Encerrando...")

