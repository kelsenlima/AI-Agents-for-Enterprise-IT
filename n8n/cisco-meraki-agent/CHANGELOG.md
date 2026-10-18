# Changelog

## [1.0.0] - 2026-10-18

Primeira versão pública.

### Adicionado
- Agente **Meraki ITOps** (n8n Agents) com instruções, 4 ferramentas e 3 skills (WAN/AutoVPN, Wi-Fi MR, proposta de mudança).
- Workflow 01: consulta somente leitura da Meraki API (`uplinks_history`, `uplinks_loss_latency`, `uplink_status`, `appliance_events`, `uplinks_usage`, `uplink_config`, `vpn_status`, `wireless_events`).
- Workflow 02: consulta somente leitura da planilha de SLA (abas `SLA`, `Estado`, `Chamados`).
- Workflow 03: relatório diário por network no Google Chat.
- Workflow 04: solicitação de mudança de uplink com aprovação por e-mail, confirmação, revalidação e aplicação.
- `scripts/configure.py` (`render`, `check`, `validate`), `config.example.json`, modelos da planilha e documentação.

### Alterado em relação à versão interna
- Todos os valores de organização viraram marcadores configuráveis (organização, URLs, e-mails, planilha, hubs, exceções, fuso).
- ID da solicitação passou a ser **aleatório** (antes: data + ID da execução).
- Credencial Meraki separada em **leitura** e **escrita** (escrita só no nó de aplicação).
- Memória entre sessões do agente desligada por padrão (o mesmo agente é usado por várias pessoas).
