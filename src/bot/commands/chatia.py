"""Comandos slash do ChatIA."""
import discord
from discord import app_commands
from discord.ext import commands
from src.utils.logger import logger


class ChatIACommands(commands.Cog):
    """Comandos do ChatIA."""
    
    def __init__(self, bot):
        """Inicializa os comandos."""
        self.bot = bot
    
    @app_commands.command(name="chatia", description="Gerencia a IA nos canais")
    @app_commands.describe(
        action="Ação a realizar",
        canal="Canal do Discord",
        texto="Texto do prompt personalizado"
    )
    @app_commands.choices(action=[
        app_commands.Choice(name="add", value="add"),
        app_commands.Choice(name="remove", value="remove"),
        app_commands.Choice(name="list", value="list"),
        app_commands.Choice(name="status", value="status"),
        app_commands.Choice(name="set-prompt", value="set-prompt"),
        app_commands.Choice(name="clear", value="clear"),
    ])
    async def chatia(
        self,
        interaction: discord.Interaction,
        action: app_commands.Choice[str],
        canal: discord.TextChannel = None,
        texto: str = None
    ):
        """Comando principal do ChatIA."""
        if not self.bot.chat_service:
            await interaction.response.send_message(
                "❌ Serviço de chat não inicializado. Contate o administrador.",
                ephemeral=True
            )
            return
        
        try:
            # Defer para operações que podem demorar
            await interaction.response.defer(ephemeral=(action.value in ["list", "status"]))
            
            if action.value == "add":
                await self._handle_add(interaction, canal)
            
            elif action.value == "remove":
                await self._handle_remove(interaction, canal)
            
            elif action.value == "list":
                await self._handle_list(interaction)
            
            elif action.value == "status":
                await self._handle_status(interaction, canal)
            
            elif action.value == "set-prompt":
                await self._handle_set_prompt(interaction, canal, texto)
            
            elif action.value == "clear":
                await self._handle_clear(interaction, canal)
        
        except Exception as e:
            logger.error(f"Erro ao executar comando: {str(e)}", exc_info=True)
            if not interaction.response.is_done():
                await interaction.response.send_message(
                    f"❌ Erro ao executar comando: {str(e)}",
                    ephemeral=True
                )
            else:
                await interaction.followup.send(
                    f"❌ Erro ao executar comando: {str(e)}",
                    ephemeral=True
                )
    
    async def _handle_add(self, interaction: discord.Interaction, canal: discord.TextChannel):
        """Adiciona IA a um canal."""
        if not canal:
            await interaction.followup.send(
                "❌ Você precisa especificar um canal!",
                ephemeral=True
            )
            return
        
        if await self.bot.chat_service.is_channel_active(canal.id):
            await interaction.followup.send(
                f"⚠️ A IA já está ativa no canal {canal.mention}",
                ephemeral=True
            )
            return
        
        await self.bot.chat_service.add_channel(canal.id)
        await interaction.followup.send(
            f"✅ IA ativada no canal {canal.mention}! A IA agora responderá às mensagens neste canal.",
            ephemeral=False
        )
    
    async def _handle_remove(self, interaction: discord.Interaction, canal: discord.TextChannel):
        """Remove IA de um canal."""
        if not canal:
            await interaction.followup.send(
                "❌ Você precisa especificar um canal!",
                ephemeral=True
            )
            return
        
        if not await self.bot.chat_service.is_channel_active(canal.id):
            await interaction.followup.send(
                f"⚠️ A IA não está ativa no canal {canal.mention}",
                ephemeral=True
            )
            return
        
        await self.bot.chat_service.remove_channel(canal.id)
        await interaction.followup.send(
            f"✅ IA removida do canal {canal.mention}. A IA não responderá mais neste canal.",
            ephemeral=False
        )
    
    async def _handle_list(self, interaction: discord.Interaction):
        """Lista canais ativos."""
        active_channels = await self.bot.chat_service.get_active_channels()
        
        if not active_channels:
            await interaction.followup.send(
                "📋 Nenhum canal está ativo no momento.",
                ephemeral=True
            )
            return
        
        # Formata lista de canais
        channels_text = []
        for channel_id in active_channels:
            channel = self.bot.get_channel(channel_id)
            if channel:
                channels_text.append(f"• {channel.mention} (`{channel.name}`)")
            else:
                channels_text.append(f"• Canal desconhecido (`{channel_id}`)")
        
        embed = discord.Embed(
            title="📋 Canais com IA Ativa",
            description="\n".join(channels_text),
            color=discord.Color.green()
        )
        
        await interaction.followup.send(embed=embed, ephemeral=True)
    
    async def _handle_status(self, interaction: discord.Interaction, canal: discord.TextChannel):
        """Mostra status de um canal."""
        if not canal:
            await interaction.followup.send(
                "❌ Você precisa especificar um canal!",
                ephemeral=True
            )
            return
        
        is_active = await self.bot.chat_service.is_channel_active(canal.id)
        
        status_text = "✅ Ativa" if is_active else "❌ Inativa"
        embed = discord.Embed(
            title=f"Status da IA em {canal.name}",
            description=f"Status: {status_text}",
            color=discord.Color.green() if is_active else discord.Color.red()
        )
        
        await interaction.followup.send(embed=embed, ephemeral=True)
    
    async def _handle_set_prompt(self, interaction: discord.Interaction, canal: discord.TextChannel, texto: str):
        """Define prompt personalizado."""
        if not canal:
            await interaction.followup.send(
                "❌ Você precisa especificar um canal!",
                ephemeral=True
            )
            return
        
        if not texto:
            await interaction.followup.send(
                "❌ Você precisa fornecer um texto para o prompt!",
                ephemeral=True
            )
            return
        
        if len(texto) > 500:
            await interaction.followup.send(
                "❌ O prompt não pode ter mais de 500 caracteres!",
                ephemeral=True
            )
            return
        
        await self.bot.chat_service.update_system_prompt(canal.id, texto)
        await interaction.followup.send(
            f"✅ Prompt personalizado definido para o canal {canal.mention}!",
            ephemeral=False
        )
    
    async def _handle_clear(self, interaction: discord.Interaction, canal: discord.TextChannel):
        """Limpa histórico de um canal."""
        if not canal:
            await interaction.followup.send(
                "❌ Você precisa especificar um canal!",
                ephemeral=True
            )
            return
        
        await self.bot.chat_service.clear_history(canal.id)
        await interaction.followup.send(
            f"✅ Histórico do canal {canal.mention} limpo com sucesso!",
            ephemeral=False
        )


async def setup(bot):
    """Função de setup do cog."""
    await bot.add_cog(ChatIACommands(bot))

