"""Interface abstrata para provedores de IA."""
from abc import ABC, abstractmethod
from typing import List, Dict, Optional


class AIProvider(ABC):
    """Interface abstrata para provedores de IA."""
    
    @abstractmethod
    async def generate_response(
        self,
        messages: List[Dict[str, str]],
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None
    ) -> str:
        """
        Gera uma resposta baseada nas mensagens fornecidas.
        
        Args:
            messages: Lista de mensagens no formato [{"role": "user/assistant/system", "content": "..."}]
            max_tokens: Número máximo de tokens na resposta
            temperature: Temperatura da geração (0.0 a 2.0)
        
        Returns:
            Resposta gerada pela IA
        
        Raises:
            Exception: Em caso de erro na API
        """
        pass
    
    @abstractmethod
    async def is_available(self) -> bool:
        """Verifica se o provedor está disponível."""
        pass

