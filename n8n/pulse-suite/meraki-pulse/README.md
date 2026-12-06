# Meraki Pulse

> Parte da / Part of [Pulse Suite](../) · v2.0.0

**PT:** Engenheiro de redes Cisco Meraki que diagnostica links, AutoVPN e Wi-Fi, e propõe mudanças com dupla aprovação.

**EN:** Cisco Meraki network engineer that diagnoses links, AutoVPN and Wi-Fi, and proposes changes behind dual approval.

## Arquivos / Files

- [`agent/instructions.md`](agent/instructions.md): instruções do agente / agent instructions
- [`tools.md`](tools.md): contrato das ferramentas / tool contracts
- [`workflows/`](workflows/): workflows n8n prontos para importar / importable n8n workflows

### Skills

- [`01-diagnostico-wan-autovpn.md`](agent/skills/01-diagnostico-wan-autovpn.md)
- [`02-diagnostico-wifi-mr.md`](agent/skills/02-diagnostico-wifi-mr.md)
- [`03-proposta-mudanca-uplink.md`](agent/skills/03-proposta-mudanca-uplink.md)
- [`04-traffic-shaping-banda.md`](agent/skills/04-traffic-shaping-banda.md)
- [`05-consulta-documentacao.md`](agent/skills/05-consulta-documentacao.md)
- [`06-firewall.md`](agent/skills/06-firewall.md)
- [`07-nova-unidade.md`](agent/skills/07-nova-unidade.md)
- [`08-inventario-ciclo-de-vida.md`](agent/skills/08-inventario-ciclo-de-vida.md)
- [`09-planejamento-estrategico.md`](agent/skills/09-planejamento-estrategico.md)
- [`10-logs-eventos.md`](agent/skills/10-logs-eventos.md)
- [`11-backup-restauracao.md`](agent/skills/11-backup-restauracao.md)

## Pré-requisitos / Prerequisites

- n8n com Agents habilitado / n8n with Agents enabled
- Modelo de linguagem com bom uso de ferramentas / tool-calling LLM
- Meraki Dashboard API (chaves separadas de leitura e escrita / separate read and write keys)
- Planilha de SLA por unidade / per-site SLA sheet (veja/see `../../cisco-meraki-agent/docs/planilha.md`)
- E-mail para aprovação / e-mail for approvals
- Canal de chat da equipe / team chat channel

## Como recriar / How to rebuild

1. **n8n → Agents → Create agent**, cole `agent/instructions.md` / paste the instructions.
2. Adicione as skills / add the skills.
3. Importe os workflows de `workflows/` e conecte-os ao agente / import the workflows and attach them to the agent.
4. Troque os marcadores `<...>` / replace the `<...>` placeholders.
5. Deixe a memória entre sessões desligada até validar o comportamento / keep cross-session memory off until validated.
