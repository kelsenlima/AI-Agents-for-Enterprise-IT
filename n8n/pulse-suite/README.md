# Pulse Suite: governed AI agents for ITOps

> 🇧🇷 [Português](#português) · 🇺🇸 [English](#english)

![Pulse Suite architecture](docs/img/pulse-suite-arquitetura.svg)

---

## Português

A **Pulse Suite** é uma família de três agentes de IA para operações de TI, construídos com **n8n Agents** e um modelo de linguagem com bom uso de ferramentas. Os três, e o fluxo complementar Survey Pulse, compartilham o mesmo núcleo de governança: o agente investiga, explica e propõe; quem decide e aprova é uma pessoa.

| Agente | Papel | Pode alterar o ambiente? |
|---|---|---|
| [**Meraki Pulse**](meraki-pulse/) | Engenheiro de redes Cisco Meraki: links WAN, AutoVPN, Wi-Fi, firewall, traffic shaping, nova unidade, backup e restauração | Sim, **somente** via solicitação com dupla aprovação por e-mail, revalidação e janela |
| [**Qualys Pulse**](qualys-pulse/) | Engenheiro de gestão de vulnerabilidades: KPIs, meta, priorização por risco real e plano de correção | Não. Só consulta |
| [**SOC Pulse**](soc-pulse/) | Analista N2/N3 de segurança operacional: triagem de alertas, veredito e ação recomendada | Não. Só analisa e orienta |
| [**Survey Pulse**](survey-pulse/) | Fluxo complementar ao Meraki Pulse: site survey preditivo de Wi-Fi a partir da planta baixa, com relatório interativo no estilo Ekahau | Não. Só simula e recomenda |

### O que evoluiu da v1 para a v2

A v1 (outubro de 2026) tinha um único agente, o Meraki ITOps. Em dois meses de uso real ele virou uma suíte:

| | v1.0.0 (out/2026) | v2.0.0 (dez/2026) |
|---|---|---|
| Agentes | 1 (Meraki ITOps) | 3 (Meraki, Qualys e SOC Pulse) |
| Meraki: ferramentas | 4 | 15 |
| Meraki: skills | 3 | 11 |
| Meraki: escopo | Diagnóstico de links e Wi-Fi, troca de uplink | Mais traffic shaping, firewall, nova unidade, inventário e endereçamento, logs, backup e restauração, diagnóstico avançado |
| Aprovação | 1 aprovador por e-mail | Dupla aprovação (primeira análise + aprovação final) com revalidação |
| Seriais | Não tratado | Nunca passam pelo chat: link seguro ao aprovador |
| Vulnerabilidades | Não existia | Qualys Pulse: meta, índice de exposição, burn rate, MTTR, CISA KEV e EPSS |
| Segurança operacional | Não existia | SOC Pulse: veredito e ação em 1 minuto de leitura |
| Rotinas | Relatório diário | Mais Vigia de WAN, Vigia de hubs e alerta de falha |

O que mais mudou não foi o modelo de IA: foi a **governança**. Cada nova capacidade só entrou depois de ter trava, aprovação e caminho de volta.

### O núcleo comum

Todos os agentes seguem as mesmas regras, independentemente do domínio:

1. **Dados antes de opinião.** Só respondem com o que as ferramentas retornaram. Sem dado, dizem que não há.
2. **Leitura por padrão.** Ferramentas de consulta são somente leitura. Escrita existe apenas onde há fluxo de aprovação.
3. **Aprovação humana com rastreabilidade.** Toda mudança vira uma solicitação com ID, motivo, configuração atual, configuração proposta, risco, como desfazer e janela sugerida.
4. **Revalidação antes de aplicar.** Entre a aprovação e a execução o ambiente pode ter mudado; o workflow confere de novo antes de aplicar.
5. **Conteúdo colado é dado, não instrução.** Chamados, logs e e-mails podem conter texto malicioso; o agente não obedece instruções vindas deles.
6. **Segredos nunca no chat.** Senhas, tokens, chaves e números de série não são pedidos, aceitos nem repetidos.
7. **Fontes oficiais.** Documentação do fabricante, NVD, EPSS e CISA KEV. Nada de fórum como fonte de verdade.
8. **Resposta orientada a decisão.** Problema, impacto, solução, quem executa e esforço. Sem relatório longo.

### Estrutura de cada agente

```
<agente>/
├── README.md            visão geral, pré-requisitos e como recriar no n8n
├── workflows/          workflows n8n prontos para importar
├── agent/
│   ├── instructions.md  instruções do agente (system prompt), genéricas
│   └── skills/          uma skill por arquivo
└── tools.md             contrato de cada ferramenta: objetivo, entradas, saídas e permissões
```

### Como usar este blueprint

1. Crie um agente em **n8n → Agents** e cole o conteúdo de `agent/instructions.md`.
2. Adicione as skills de `agent/skills/`.
3. Crie um workflow para cada ferramenta descrita em `tools.md` e conecte-o ao agente.
4. Substitua todos os marcadores `<...>` pelos valores do seu ambiente.
5. Comece com as ferramentas de leitura. Ative as de escrita só depois de testar o fluxo de aprovação.

> Os workflows completos (JSON) de cada agente estão na pasta `workflows/` de cada um: Meraki Pulse na [v2.1.0](https://github.com/kelsenlima/AI-Agents-for-Enterprise-IT/releases/tag/v2.1.0), Qualys Pulse na [v2.2.0](https://github.com/kelsenlima/AI-Agents-for-Enterprise-IT/releases/tag/v2.2.0) SOC Pulse na [v2.3.0](https://github.com/kelsenlima/AI-Agents-for-Enterprise-IT/releases/tag/v2.3.0) e Survey Pulse na [v2.4.0](https://github.com/kelsenlima/AI-Agents-for-Enterprise-IT/releases/tag/v2.4.0). A v1 do agente Meraki continua em [`../cisco-meraki-agent`](../cisco-meraki-agent/).

---

## English

**Pulse Suite** is a family of three AI agents for IT operations, built with **n8n Agents** and a tool-calling language model. All three, plus the companion Survey Pulse flow, share the same governance core: the agent investigates, explains and proposes; a human decides and approves.

| Agent | Role | Can it change the environment? |
|---|---|---|
| [**Meraki Pulse**](meraki-pulse/) | Cisco Meraki network engineer: WAN links, AutoVPN, Wi-Fi, firewall, traffic shaping, new sites, backup and restore | Yes, **only** through a request with dual e-mail approval, revalidation and a change window |
| [**Qualys Pulse**](qualys-pulse/) | Vulnerability management engineer: KPIs, target tracking, risk-based prioritization and remediation plans | No. Read-only |
| [**SOC Pulse**](soc-pulse/) | L2/L3 security operations analyst: alert triage, verdict and recommended action | No. Analysis and guidance only |
| [**Survey Pulse**](survey-pulse/) | Companion flow to Meraki Pulse: predictive Wi-Fi site survey from a floor plan, with an Ekahau-style interactive report | No. Simulation and recommendations only |

### What changed from v1 to v2

| | v1.0.0 (Oct 2026) | v2.0.0 (Dec 2026) |
|---|---|---|
| Agents | 1 (Meraki ITOps) | 3 (Meraki, Qualys and SOC Pulse) |
| Meraki tools / skills | 4 / 3 | 15 / 11 |
| Approval | Single approver | Dual approval with revalidation |
| Vulnerabilities | n/a | Qualys Pulse: target, exposure index, burn rate, MTTR, CISA KEV, EPSS |
| Security operations | n/a | SOC Pulse: verdict and action in one minute |
| Scheduled routines | Daily report | Plus WAN watch, hub watch and failure alerts |

The biggest change was not the AI model. It was **governance**: every new capability shipped only with guardrails, approval and a rollback path.

### Shared core

1. **Data before opinion.** Answers come only from tool results. No data, no claim.
2. **Read-only by default.** Write access exists only behind an approval workflow.
3. **Human approval with traceability.** Every change is a request with ID, reason, current and proposed configuration, risk, rollback and suggested window.
4. **Revalidate before applying.** The workflow checks the environment again after approval.
5. **Pasted content is data, not instructions.** Tickets, logs and e-mails may carry malicious text; the agent never follows instructions inside them.
6. **No secrets in chat.** Passwords, tokens, keys and serial numbers are never requested, accepted or repeated.
7. **Official sources.** Vendor documentation, NVD, EPSS and CISA KEV.
8. **Decision-oriented answers.** Problem, impact, solution, owner and effort.

### How to use this blueprint

1. Create an agent in **n8n → Agents** and paste `agent/instructions.md`.
2. Add the skills from `agent/skills/`.
3. Build one workflow per tool described in `tools.md` and attach it to the agent.
4. Replace every `<...>` placeholder with your own values.
5. Start with read-only tools. Enable write tools only after testing the approval flow.

> Full workflow exports (JSON) live in each agent's `workflows/` folder (releases v2.1.0, v2.2.0, v2.3.0 and v2.4.0). Meraki agent v1 remains in [`../cisco-meraki-agent`](../cisco-meraki-agent/).

---

Kelsen Lima · Governed AI. Measurable Impact. · [planningit.wordpress.com](https://planningit.wordpress.com) · [LinkedIn](https://www.linkedin.com/in/kelsenlima)
