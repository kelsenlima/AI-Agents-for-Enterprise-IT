# Changelog

Todas as mudanças relevantes deste repositório / All notable changes to this repository.

## [2.4.0] - 2026-12-22

### Survey Pulse: site survey preditivo de Wi-Fi / predictive Wi-Fi site survey
- Novo fluxo complementar ao Meraki Pulse em `n8n/pulse-suite/survey-pulse`, com workflow genérico, relatório de exemplo e planta de exemplo.

### O que ele traz / What it brings
- **Da planta ao survey em cerca de um minuto.** Formulário no n8n recebe a planta; o Gemini no Vertex AI devolve contorno, ambientes com ocupantes e paredes com material em JSON estruturado.
- **Cobertura e capacidade.** Quantidade e posição das antenas por sinal mínimo em 95% da área e por airtime e clientes por antena, no mesmo raciocínio do Ekahau.
- **Bandas e canais.** Dual-band, tri-band com 6 GHz (Wi-Fi 6E/7), só 5 GHz ou só 2,4 GHz, com plano de canais e rádios 2,4 por antena.
- **Relatório interativo.** Mapa de calor por banda, oito visualizações, requisitos aprovado/reprovado, antenas arrastáveis, link de internet recomendado, CSV e PDF assinado.
- **Governança.** Não altera nada no Meraki: aplicar o plano no Dashboard continua com o Meraki Pulse, com aprovação humana.

## [2.3.0] - 2026-12-06

### SOC Pulse: workflows completos / full workflows
- 2 workflows n8n genéricos em `n8n/pulse-suite/soc-pulse/workflows`.

### O que melhorou / What improved
- **Inteligência de ameaças.** Reputação de IP, domínio ou hash em fontes externas (por exemplo Shodan InternetDB, GreyNoise e ipinfo) e checagem no catálogo CISA KEV, num único workflow.
- **Histórico de chamados.** O sistema de chamados vira base de conhecimento em modo leitura: o agente encontra precedentes por IP, host ou tipo de alerta e mostra como foram tratados.
- Somados às ferramentas do Qualys Pulse e do Meraki Pulse, o SOC Pulse entrega veredito e ação em 1 minuto de leitura, sem executar nada.

## [2.2.0] - 2026-12-06

### Qualys Pulse: workflows completos / full workflows
- 4 workflows n8n genéricos em `n8n/pulse-suite/qualys-pulse/workflows`.

### O que melhorou / What improved
- **Coleta com histórico.** A coleta da API do Qualys grava cada fotografia, o que permite comparar datas e medir tendência.
- **Métrica da meta.** Cálculo da meta de severidade 4 e 5 com ritmo necessário e base para índice de exposição, burn rate e MTTR.
- **Resumo semanal** da evolução para a liderança.
- **Alerta de falha** da coleta, para a métrica nunca ficar velha sem ninguém perceber.

## [2.1.0] - 2026-12-06

### Meraki Pulse: workflows completos / full workflows
- 16 workflows n8n genéricos em `n8n/pulse-suite/meraki-pulse/workflows`, prontos para importar / 16 importable generic workflows.

### O que melhorou em relação à v1 / What improved since v1
- **De 4 para 16 workflows.** Ferramentas novas: firewall (leitura e auditoria), inventário e próximo bloco de IP livre, logs e tráfego por aplicação, diagnóstico avançado (hubs, túneis, ping de teste, localizar cliente, licenciamento), documentação oficial.
- **Mudanças mais seguras.** Dupla aprovação por e-mail (primeira análise + aprovação final), pedido com validade, revalidação da configuração antes de aplicar e backup automático antes de mudanças relevantes.
- **Novas ações com aprovação.** Provisionar unidade nova (questionário, plano, criação clonando a unidade modelo, diagnóstico e correção) e restaurar configuração (simulação, diferenças e restauração parcial).
- **Seriais fora do chat.** Link seguro para associar equipamentos sem expor números de série.
- **Rotinas.** Vigia de WAN (pede a troca sozinho em horário comercial), relatório diário por unidade e alerta de falha dos workflows.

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
