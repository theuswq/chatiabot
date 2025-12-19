# Guia de Contribuição

Obrigado por considerar contribuir com o ChatIABot! Este documento fornece diretrizes para contribuir com o projeto.

## Como Contribuir

### Reportar Bugs

Se você encontrou um bug:

1. Verifique se o bug já não foi reportado nas [Issues](https://github.com/theuswq/chatiabot/issues)
2. Se não foi reportado, crie uma nova issue com:
   - Descrição clara do problema
   - Passos para reproduzir
   - Comportamento esperado vs. comportamento atual
   - Versão do Python e dependências

### Sugerir Funcionalidades

1. Verifique se a funcionalidade já não foi sugerida
2. Crie uma issue descrevendo:
   - O problema que a funcionalidade resolveria
   - Como você imagina que funcionaria
   - Benefícios para os usuários

### Pull Requests

1. **Fork o repositório**
2. **Crie uma branch** para sua feature (`git checkout -b feature/MinhaFeature`)
3. **Siga os padrões de código:**
   - Use type hints
   - Siga PEP 8
   - Documente funções e classes
   - Mantenha testes atualizados (quando aplicável)
4. **Commit suas mudanças** (`git commit -m 'Adiciona MinhaFeature'`)
5. **Push para a branch** (`git push origin feature/MinhaFeature`)
6. **Abra um Pull Request**

## Padrões de Código

### Python

- Use Python 3.10+
- Siga PEP 8
- Use type hints quando possível
- Documente funções e classes com docstrings
- Mantenha linhas com no máximo 100 caracteres

### Estrutura

- Mantenha a arquitetura limpa
- Separe responsabilidades
- Use injeção de dependências
- Evite acoplamento forte

### Commits

- Use mensagens de commit descritivas
- Use o formato: `tipo: descrição curta`
- Tipos: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`

## Testes

Quando possível, adicione testes para novas funcionalidades. Testes ajudam a garantir que o código funciona corretamente e previne regressões.

## Perguntas?

Se tiver dúvidas, abra uma issue ou entre em contato com o mantenedor.

Obrigado por contribuir! 🎉

