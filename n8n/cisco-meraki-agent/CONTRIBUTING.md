# Contribuindo

> Este projeto fica em `n8n/cisco-meraki-agent/` dentro do repositório `ai-agent`. Rode os comandos abaixo a partir desta pasta.

Obrigado por ajudar! Algumas regras para manter o repositório utilizável por qualquer organização.

## Fluxo

1. Faça a mudança no seu n8n e exporte o workflow (*Download*).
2. Troque **tudo** o que for da sua organização por marcadores no formato `__NOME__` (veja a tabela de marcadores no README). Se criar um marcador novo, inclua-o em `config.example.json`, em `scripts/configure.py` (lista `REQUIRED`, se for obrigatório) e na tabela do README.
3. Remova do JSON: `id`, `versionId`, `meta.instanceId`, `pinData` e os IDs reais das credenciais (deixe só o `name` ou um marcador `__CRED_*_ID__`).
4. Rode:
   ```bash
   python scripts/configure.py check
   python scripts/configure.py validate --dir workflows
   ```
5. Abra o PR descrevendo o que muda no comportamento do agente ou do relatório.

## Estilo

- Mensagens, instruções e skills em **pt-BR**; traduções em arquivos separados são bem-vindas.
- Nós Code: deixe as constantes configuráveis no topo, com um comentário `// CONFIG:`.
- Toda conclusão do agente precisa vir com número; toda mudança, com aprovação humana. PRs que dão ao agente acesso direto de escrita não serão aceitos.
- Dados de exemplo sempre fictícios (`exemplo.com`, `Filial Norte`, `Operadora A`, IPs de documentação `192.0.2.0/24`).
