# AI Agents for Enterprise IT

**Governed AI. Measurable Impact.**

Open-source AI agents for enterprise IT operations and infrastructure, designed to improve operational efficiency, strengthen governance, and support measurable business outcomes.

Agentes de IA open source para operações de TI e infraestrutura corporativa, projetados para aumentar a eficiência operacional, fortalecer a governança e apoiar resultados mensuráveis para o negócio.

## Agents / Agentes

| Agent | Platform | Description |
|---|---|---|
| [**Cisco Meraki ITOps**](n8n/cisco-meraki-agent) · v1.0.0 | n8n | Diagnoses Cisco Meraki WAN links, AutoVPN, and Wi-Fi using Dashboard API data; sends daily reports to Google Chat and proposes uplink changes subject to human approval. |
| [**Pulse Suite**](n8n/pulse-suite) · v2.4.0 | n8n Agents | Three governed ITOps agents sharing one governance core: **Meraki Pulse** (network engineer, changes behind dual approval), **Qualys Pulse** (vulnerability KPIs and remediation plans, read-only) and **SOC Pulse** (security alert triage with verdict and action, read-only), plus **Survey Pulse**, a companion flow to Meraki Pulse for predictive Wi-Fi site surveys from a floor plan (Gemini + RF model, Ekahau-style report). / Três agentes de ITOps e um fluxo de site survey com o mesmo núcleo de governança. |

## Architecture / Arquitetura

Each agent is organized in its own directory, grouped by execution platform, with dedicated documentation, templates, workflows, and configuration scripts where applicable.

Cada agente fica organizado em seu próprio diretório, agrupado pela plataforma de execução, com documentação, modelos, workflows e scripts de configuração, quando aplicáveis.

```text
AI-Agents-for-Enterprise-IT/
├── n8n/
│   ├── cisco-meraki-agent/
│   └── pulse-suite/
│       ├── meraki-pulse/
│       ├── qualys-pulse/
│       ├── soc-pulse/
│       └── survey-pulse/
├── .github/
├── LICENSE
├── README.md
└── SECURITY.md
```

## Engineering Principles / Princípios de Engenharia

- **Evidence over assumptions:** Agent conclusions must be supported by measurable data.
- **Human-in-the-loop:** Agents may analyze and recommend; production changes require explicit human approval.
- **Security by design:** Organization-specific values must use placeholders, and secrets must never be committed to the repository.
- **Transparency and auditability:** Recommendations should be traceable to their supporting evidence.
- **Measurable impact:** Agents should be evaluated through operational metrics, reliability, and business value.

### Princípios em português

- **Dados antes de opinião:** conclusões sustentadas por evidências mensuráveis.
- **Humano no circuito:** mudanças em produção exigem aprovação explícita.
- **Segurança desde a concepção:** segredos não devem ser publicados no repositório.
- **Transparência e auditabilidade:** recomendações devem ser rastreáveis às evidências que as sustentam.
- **Impacto mensurável:** avaliação por métricas operacionais, confiabilidade e valor para o negócio.

## Roadmap / Próximos Passos

The project aims to evolve through reusable enterprise AI agents, standardized governance practices, security controls, and measurable operational outcomes.

O projeto busca evoluir com agentes corporativos reutilizáveis, práticas padronizadas de governança, controles de segurança e resultados operacionais mensuráveis.

## License / Licença

Released under the [MIT License](LICENSE).