"""Evento de mensagem do bot."""
from discord.ext import commands
from src.utils.logger import logger


class MessageEvents(commands.Cog):
    """Eventos relacionados a mensagens."""
    
    def __init__(self, bot):
        """Inicializa os eventos."""
        self.bot = bot
    
    @commands.Cog.listener()
    async def on_message(self, message):
        """Evento quando uma mensagem é enviada."""
        # Ignora mensagens do próprio bot
        if message.author == self.bot.user:
            return
        
        # Ignora mensagens de outros bots
        if message.author.bot:
            return
        
        # Ignora mensagens em DMs
        if not message.guild:
            return
        
        # Ignora se o bot não tem serviço de chat
        if not self.bot.chat_service:
            return
        
        # Verifica se o canal está ativo
        if not await self.bot.chat_service.is_channel_active(message.channel.id):
            return
        
        # Ignora se a mensagem começa com comando (para evitar loops)
        if message.content.startswith("!"):
            return
        
        # Processa a mensagem
        try:
            # Mostra que o bot está digitando
            async with message.channel.typing():
                response = await self.bot.chat_service.process_message(
                    message.channel.id,
                    message.content
                )
                
                if response:
                    # Limita o tamanho da resposta (limite do Discord: 2000 caracteres)
                    if len(response) > 2000:
                        response = response[:1997] + "..."
                    
                    await message.reply(response)
                    logger.info(f"Resposta enviada no canal {message.channel.id}")
        
        except Exception as e:
            logger.error(f"Erro ao processar mensagem: {str(e)}", exc_info=True)
            # Não envia mensagem de erro para não poluir o chat


async def setup(bot):
    """Função de setup do cog."""
    await bot.add_cog(MessageEvents(bot))

