"""Implementação do provedor OpenAI."""
import asyncio
from typing import List, Dict, Optional
from openai import AsyncOpenAI
from src.ai.provider import AIProvider
from src.utils.config import Config
from src.utils.logger import logger


class OpenAIProvider(AIProvider):
    """Provedor de IA usando OpenAI API."""
    
    def __init__(self):
        """Inicializa o cliente OpenAI."""
        self.client = AsyncOpenAI(api_key=Config.OPENAI_API_KEY)
        self.model = Config.AI_MODEL
        self.default_temperature = Config.AI_TEMPERATURE
        self.default_max_tokens = Config.AI_MAX_TOKENS
    
    async def generate_response(
        self,
        messages: List[Dict[str, str]],
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None
    ) -> str:
        """
        Gera uma resposta usando a API da OpenAI.
        
        Args:
            messages: Lista de mensagens formatadas
            max_tokens: Número máximo de tokens (usa padrão se None)
            temperature: Temperatura (usa padrão se None)
        
        Returns:
            Resposta gerada pela IA
        
        Raises:
            Exception: Em caso de erro na API
        """
        try:
            response = await asyncio.wait_for(
                self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    max_tokens=max_tokens or self.default_max_tokens,
                    temperature=temperature or self.default_temperature
                ),
                timeout=30.0  # Timeout de 30 segundos
            )
            
            if not response.choices or not response.choices[0].message:
                raise Exception("Resposta vazia da API")
            
            return response.choices[0].message.content.strip()
        
        except asyncio.TimeoutError:
            logger.error("Timeout ao gerar resposta da IA")
            raise Exception("A IA demorou muito para responder. Tente novamente.")
        
        except Exception as e:
            logger.error(f"Erro ao gerar resposta da IA: {str(e)}", exc_info=True)
            raise Exception(f"Erro ao comunicar com a IA: {str(e)}")
    
    async def is_available(self) -> bool:
        """Verifica se a API da OpenAI está disponível."""
        try:
            # Testa com uma requisição simples
            await asyncio.wait_for(
                self.client.models.list(),
                timeout=5.0
            )
            return True
        except Exception:
            return False

