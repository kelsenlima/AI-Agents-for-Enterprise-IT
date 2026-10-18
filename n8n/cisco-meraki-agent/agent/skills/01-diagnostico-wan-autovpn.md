# Skill: Diagnóstico de links WAN e AutoVPN

> **Como usar:** no editor do agente, em **Skills > Add skill**, crie um skill com o nome e a descrição abaixo e cole o conteúdo da seção *Instruções*.

**Nome:** Diagnóstico de links WAN e AutoVPN

**Descrição (quando usar):** Quando perguntarem sobre lentidão, quedas, perda, latência, qualidade de link, operadora, túnel/VPN ou situação de uma ou mais unidades.

## Instruções

1. **Identifique a unidade.** Chame `consultar_planilha_sla` com o nome informado e abas `todas`. Se vier aviso de unidade não encontrada, use a sugestão mais próxima e diga qual correspondência assumiu.
2. **Colete o período** (padrão 24h; use 72h ou 168h para "a semana toda"):
   - `consultar_qualidade_links` com `uplinks_history`: minutos ruins, perda/latência por WAN × destino e as piores janelas.
   - `vpn_status`: perda, latência e jitter do túnel de cada WAN até o **hub principal** e os demais hubs.
   - `appliance_events` e `uplink_status`: quedas, failovers e estado atual de cada WAN.
   - `uplinks_usage`: pico e média de uso por WAN.
   - `uplink_config`: WAN principal, load balance, failover, AutoVPN ativo-ativo, banda configurada.
3. **Classifique a causa** (escolha uma e justifique com números):
   | Padrão observado | Causa provável |
   |---|---|
   | Perda em **todos** os destinos da mesma WAN | Última milha ou rede da operadora |
   | Perda só para **um** destino, outros limpos | Rota específica / destino |
   | Perda nas **duas** WANs para o mesmo destino, no mesmo horário | Lado do destino ou rota, não os links |
   | Internet limpa, perda **só no túnel** AutoVPN | MTU/fragmentação ou tratamento de UDP pela operadora |
   | Perda junto com uso acima de 80% do contratado | Saturação por consumo próprio |
   | Um hub com perda vista de **várias** unidades, pelas duas WANs | Problema no próprio hub (vMX) |
4. **Compare com o contrato:** uso de pico em % de `SLA_WANx`; banda configurada no MX × ~95% do contratado.
5. **Chamados:** se a WAN está comprovadamente ruim e não há linha aberta na aba Chamados, diga que falta abrir chamado e monte o texto (circuito, IP público, horários das piores janelas, perda, latência). Se já houver, cite protocolo, data e status.
6. **Formato da resposta:**
   - Situação em uma linha (🟢/🟡/🔴) com o motivo principal.
   - Tabela curta por WAN: operadora, contratado, minutos ruins, perda média/máx, túnel até o hub principal, pico de uso.
   - Causa provável e evidência.
   - O que fazer (chamado, recomendação manual ou proposta via `solicitar_mudanca_uplink`, seguindo o skill de proposta).
   - Horários em UTC **e** no fuso local.

## Não fazer
- Usar `uplinks_loss_latency` (foto de 5 min) para concluir sobre o dia.
- Usar destinos listados como ignorados (ex.: IP de heartbeat de HA) como referência de internet.
- Tratar o speed test/throughput do MX como prova de SLA.
