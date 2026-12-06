# Changelog

Todas as mudanças relevantes deste repositório / All notable changes to this repository.

## [2.0.0] - 2026-12-06

### Adicionado / Added
- **Pulse Suite** (`n8n/pulse-suite`): família de três agentes de IA para ITOps com o mesmo núcleo de governança / family of three governed ITOps agents.
- **Meraki Pulse**: evolução do agente Meraki ITOps (v1). 11 skills e 15 ferramentas: troca de WAN, traffic shaping, firewall, nova unidade, inventário e endereçamento, logs, backup e restauração, diagnóstico avançado / evolution of Meraki ITOps v1.
- **Qualys Pulse** (novo / new): gestão de vulnerabilidades com KPIs (índice de exposição, burn rate, MTTR, SLA), priorização por CISA KEV e EPSS, e plano de correção. Somente leitura / read-only.
- **SOC Pulse** (novo / new): triagem de alertas de segurança com veredito, devolutiva "faça, como, por quê", guia por tipo de alerta e lista do que nunca bloquear. Não executa nada / executes nothing.
- Diagrama de arquitetura da suíte / suite architecture diagram.

### Alterado / Changed
- Aprovação de mudanças do Meraki passou a ser **dupla** (primeira análise + aprovação final), com revalidação antes de aplicar / Meraki changes now require **dual approval** with revalidation.
- Números de série nunca passam pelo chat: link seguro enviado ao aprovador final / serial numbers never go through chat.

### Observação / Note
- Esta release publica o **blueprint** (instruções, skills e contratos de ferramentas). Os workflows JSON de cada agente virão nas próximas releases / this release ships the **blueprint**; workflow JSON exports follow in upcoming releases.

## [1.0.0] - 2026-10-18

### Adicionado / Added
- Agente Cisco Meraki ITOps (n8n) com 4 workflows e 3 skills. Detalhes em [`n8n/cisco-meraki-agent/CHANGELOG.md`](n8n/cisco-meraki-agent/CHANGELOG.md).
