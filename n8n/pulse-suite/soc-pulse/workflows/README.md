# SOC Pulse · workflows (v2.3.0)

| Arquivo / File | Tipo / Type | O que faz / What it does |
|---|---|---|
| [`inteligencia-de-ameacas.json`](inteligencia-de-ameacas.json) | Ferramenta | Reputação de IP, domínio ou hash em fontes externas |
| [`historico-de-chamados.json`](historico-de-chamados.json) | Ferramenta | Precedentes e leitura de chamado no sistema de chamados |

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
