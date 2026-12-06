# SOC Pulse

> Parte da / Part of [Pulse Suite](../) · v2.0.0

**PT:** Analista N2/N3 de segurança operacional: triagem de alertas, veredito e ação recomendada em 1 minuto de leitura. Não executa nada.

**EN:** L2/L3 security operations analyst: alert triage, verdict and a recommended action readable in one minute. Executes nothing.

## Arquivos / Files

- [`agent/instructions.md`](agent/instructions.md): instruções do agente / agent instructions
- [`tools.md`](tools.md): contrato das ferramentas / tool contracts
- [`workflows/`](workflows/): workflows n8n prontos para importar / importable n8n workflows

### Skills

- (sem skills; o método está nas instruções / no skills; the method lives in the instructions)

## Pré-requisitos / Prerequisites

- n8n com Agents habilitado / n8n with Agents enabled
- Modelo de linguagem com bom uso de ferramentas / tool-calling LLM
- Chaves gratuitas de inteligência de ameaças (GreyNoise, AbuseIPDB, VirusTotal) / free threat-intel keys
- Sistema de chamados em modo leitura como base de conhecimento / ticketing system, read-only
- Qualys Pulse e Meraki Pulse instalados (reaproveita ferramentas) / Qualys Pulse and Meraki Pulse (shared tools)

## Como recriar / How to rebuild

1. **n8n → Agents → Create agent**, cole `agent/instructions.md` / paste the instructions.
2. Adicione as skills / add the skills.
3. Importe os workflows de `workflows/` e conecte-os ao agente / import the workflows and attach them to the agent.
4. Troque os marcadores `<...>` / replace the `<...>` placeholders.
5. Deixe a memória entre sessões desligada até validar o comportamento / keep cross-session memory off until validated.
