# Meraki Pulse · workflows (v2.1.0)

| Arquivo / File | Tipo / Type | O que faz / What it does |
|---|---|---|
| [`consultar-qualidade-dos-links.json`](consultar-qualidade-dos-links.json) | Ferramenta | Perda, latência, jitter por WAN e status do AutoVPN |
| [`consultar-planilha-sla.json`](consultar-planilha-sla.json) | Ferramenta | Banda contratada, horário e chamados por unidade |
| [`consultar-documentacao-oficial.json`](consultar-documentacao-oficial.json) | Ferramenta | Busca na documentação oficial Meraki |
| [`consultar-e-auditar-firewall.json`](consultar-e-auditar-firewall.json) | Ferramenta | Leitura e auditoria de todas as seções de firewall |
| [`inventario-e-enderecamento.json`](inventario-e-enderecamento.json) | Ferramenta | Inventário, firmware, licenças e próximo bloco de IP livre |
| [`logs-e-trafego.json`](logs-e-trafego.json) | Ferramenta | Eventos e tráfego por aplicação |
| [`diagnostico-avancado.json`](diagnostico-avancado.json) | Ferramenta | Hubs, túneis, ping de teste, localizar cliente, licenciamento |
| [`backup-de-configuracao.json`](backup-de-configuracao.json) | Ferramenta | Backup sob demanda e diferenças |
| [`solicitar-mudanca-uplink.json`](solicitar-mudanca-uplink.json) | Escrita com aprovação | Pedido de mudança (uplink, shaping, firewall) com aprovação, revalidação e aplicação |
| [`dupla-aprovacao-1-aprovador.json`](dupla-aprovacao-1-aprovador.json) | Aprovação | Primeira análise da dupla aprovação |
| [`provisionar-nova-unidade.json`](provisionar-nova-unidade.json) | Escrita com aprovação | Planejar, criar, diagnosticar e corrigir unidade nova |
| [`restaurar-configuracao.json`](restaurar-configuracao.json) | Escrita com aprovação | Restauração parcial ou total a partir de backup |
| [`associar-equipamentos-link-seguro.json`](associar-equipamentos-link-seguro.json) | Escrita controlada | Link seguro para informar seriais fora do chat |
| [`vigia-de-wan.json`](vigia-de-wan.json) | Rotina | Confere as WANs em horário comercial e pede a troca quando necessário |
| [`relatorio-diario-de-links-por-network.json`](relatorio-diario-de-links-por-network.json) | Rotina | Relatório diário por unidade no chat da equipe |
| [`alerta-de-falha.json`](alerta-de-falha.json) | Rotina | Avisa quando um workflow da suíte falha |

## Como importar / How to import

1. No n8n: **Workflows → Import from file** e selecione o JSON / *Workflows → Import from file*.
2. Crie as credenciais indicadas em cada nó (aparecem como `<SUA_CREDENCIAL>`) / create the credentials shown as `<SUA_CREDENCIAL>`.
3. Troque os marcadores / replace the placeholders:

| Marcador | O que colocar / What to set |
|---|---|
| `<ORG_ID>` | ID da sua organização / your organization ID |
| `<NETWORK_ID>`, `<ID>`, `<WORKFLOW_ID>` | IDs do seu ambiente (networks, planilhas, data tables, subworkflows) / your environment IDs |
| `<EMAIL>`, `<APROVADOR>`, `<APROVADOR_1>`, `<GRUPO>` | Destinatários e aprovadores / recipients and approvers |
| `<N8N_BASE_URL>`, `<URL>`, `<GOOGLE_CHAT_WEBHOOK_URL>`, `<GOOGLE_SHEET_URL>`, `<JIRA_BASE_URL>` | URLs do seu ambiente / your URLs |
| `<IP>`, `<CIDR>`, `<NOME_DA_FAIXA>` | Endereçamento e faixas reservadas / addressing and reserved ranges |
| `<UNIDADE>`, `<OPERADORA>`, `<MX_NAME>`, `<HOST>`, `<SERIAL>`, `<EMPRESA>`, `<ASN>`, `<PROJ>` | Nomes do seu ambiente / names from your environment |
| `<BASE64_IMAGE>` | Logo opcional dos e-mails / optional e-mail logo |

4. Teste cada workflow isolado antes de ligá-lo ao agente. Todos vêm **desativados** / test each workflow before attaching it; all ship **inactive**.

> Os JSONs foram gerados a partir de um ambiente real e passaram por limpeza automática e auditoria: sem credenciais, dados de execução, e-mails, IPs, nomes de host ou de unidades. / Exported from a real environment, then scrubbed and audited.
