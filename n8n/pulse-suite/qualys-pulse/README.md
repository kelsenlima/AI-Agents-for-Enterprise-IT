# Qualys Pulse

> Parte da / Part of [Pulse Suite](../) · v2.0.0

**PT:** Engenheiro de gestão de vulnerabilidades: KPIs, meta, priorização por risco real e plano de correção. Somente leitura.

**EN:** Vulnerability management engineer: KPIs, target tracking, risk-based prioritization and remediation plans. Read-only.

## Arquivos / Files

- [`agent/instructions.md`](agent/instructions.md): instruções do agente / agent instructions
- [`tools.md`](tools.md): contrato das ferramentas / tool contracts
- [`workflows/`](workflows/): workflows n8n prontos para importar / importable n8n workflows

### Skills

- [`01-status-da-meta.md`](agent/skills/01-status-da-meta.md)
- [`02-plano-de-correcao.md`](agent/skills/02-plano-de-correcao.md)
- [`03-frameworks-governanca.md`](agent/skills/03-frameworks-governanca.md)
- [`04-cve-fontes-oficiais.md`](agent/skills/04-cve-fontes-oficiais.md)

## Pré-requisitos / Prerequisites

- n8n com Agents habilitado / n8n with Agents enabled
- Modelo de linguagem com bom uso de ferramentas / tool-calling LLM
- API do Qualys VMDR com perfil de leitura / Qualys VMDR API, read-only profile
- Tabelas para histórico (n8n Data Tables, planilha ou banco) / history tables
- Acesso a NVD, EPSS e CISA KEV (públicos) / NVD, EPSS and CISA KEV (public)

## Como recriar / How to rebuild

1. **n8n → Agents → Create agent**, cole `agent/instructions.md` / paste the instructions.
2. Adicione as skills / add the skills.
3. Importe os workflows de `workflows/` e conecte-os ao agente / import the workflows and attach them to the agent.
4. Troque os marcadores `<...>` / replace the `<...>` placeholders.
5. Deixe a memória entre sessões desligada até validar o comportamento / keep cross-session memory off until validated.
