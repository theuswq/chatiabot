"""Modelo de contexto de chat."""
from dataclasses import dataclass, field
from typing import List, Dict, Optional
from datetime import datetime


@dataclass
class ChatMessage:
    """Representa uma mensagem no histórico."""
    role: str  # 'user' ou 'assistant'
    content: str
    timestamp: datetime = field(default_factory=datetime.now)


@dataclass
class ChatContext:
    """Contexto de conversa de um canal."""
    channel_id: int
    is_active: bool = False
    system_prompt: str = "Você é um assistente útil e amigável no Discord."
    messages: List[ChatMessage] = field(default_factory=list)
    last_updated: datetime = field(default_factory=datetime.now)
    
    def add_message(self, role: str, content: str):
        """Adiciona uma mensagem ao histórico."""
        message = ChatMessage(role=role, content=content)
        self.messages.append(message)
        self.last_updated = datetime.now()
    
    def get_messages_for_ai(self, max_size: int) -> List[Dict[str, str]]:
        """Retorna as mensagens formatadas para a IA."""
        # Inclui o system prompt
        formatted = [{"role": "system", "content": self.system_prompt}]
        
        # Pega as últimas N mensagens
        recent_messages = self.messages[-max_size:] if len(self.messages) > max_size else self.messages
        
        for msg in recent_messages:
            formatted.append({
                "role": msg.role,
                "content": msg.content
            })
        
        return formatted
    
    def clear_history(self):
        """Limpa o histórico de mensagens."""
        self.messages.clear()
        self.last_updated = datetime.now()
    
    def to_dict(self) -> dict:
        """Converte para dicionário (para persistência)."""
        return {
            "channel_id": self.channel_id,
            "is_active": self.is_active,
            "system_prompt": self.system_prompt,
            "messages": [
                {
                    "role": msg.role,
                    "content": msg.content,
                    "timestamp": msg.timestamp.isoformat()
                }
                for msg in self.messages
            ],
            "last_updated": self.last_updated.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'ChatContext':
        """Cria uma instância a partir de um dicionário."""
        from datetime import datetime
        
        context = cls(
            channel_id=data["channel_id"],
            is_active=data.get("is_active", False),
            system_prompt=data.get("system_prompt", "Você é um assistente útil e amigável no Discord.")
        )
        
        for msg_data in data.get("messages", []):
            context.messages.append(
                ChatMessage(
                    role=msg_data["role"],
                    content=msg_data["content"],
                    timestamp=datetime.fromisoformat(msg_data["timestamp"])
                )
            )
        
        context.last_updated = datetime.fromisoformat(data.get("last_updated", datetime.now().isoformat()))
        return context

