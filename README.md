# ai-agent

Agentes de IA para operações de TI e infraestrutura, prontos para importar, configurar e usar. Cada agente fica numa pasta própria, organizada pela plataforma onde roda, com documentação, modelos e um script de configuração que troca tudo o que é específico da sua organização.

*AI agents for IT operations and infrastructure, ready to import, configure and run. Each agent lives in its own folder, grouped by the platform it runs on, with documentation, templates and a configuration script that replaces everything specific to your organization.*

## Agentes / Agents

| Agente | Plataforma | O que faz | What it does |
|---|---|---|---|
| [**Cisco Meraki ITOps**](n8n/cisco-meraki-agent) | n8n | Diagnostica links WAN, AutoVPN e Wi-Fi Cisco Meraki com dados da Dashboard API, envia relatório diário no Google Chat e propõe mudanças de uplink com aprovação humana | Diagnoses Cisco Meraki WAN links, AutoVPN and Wi-Fi from Dashboard API data, posts a daily report to Google Chat and proposes uplink changes with human approval |

## Estrutura / Layout

```
ai-agent/
├── n8n/
│   └── cisco-meraki-agent/     # workflows, agente, skills, docs e scripts
├── .github/                    # CI por agente e templates de issue
└── LICENSE
```

## Princípios / Principles

- **Dados antes de opinião:** toda conclusão do agente vem com o número que a sustenta. *Every conclusion comes with the number behind it.*
- **Humano no circuito:** agentes leem; mudanças em produção passam por aprovação explícita. *Agents read; production changes require explicit human approval.*
- **Sem segredos no repositório:** valores de organização são marcadores, e o CI bloqueia chaves, tokens e e-mails reais. *Org-specific values are placeholders; CI blocks keys, tokens and real emails.*

## Licença / License

[MIT](LICENSE)
