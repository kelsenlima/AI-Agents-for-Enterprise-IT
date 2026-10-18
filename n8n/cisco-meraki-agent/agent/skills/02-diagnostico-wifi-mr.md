# Skill: Diagnóstico de Wi-Fi (MR)

**Nome:** Diagnóstico de Wi-Fi MR

**Descrição (quando usar):** Quando o problema citado for Wi-Fi: desconexões, sinal fraco, roaming, senha, "cai a chamada no Wi-Fi", um andar ou sala específica.

## Instruções

1. Chame `consultar_qualidade_links` com `tipo_consulta = wireless_events` para a unidade (24h por padrão).
2. Leia a distribuição por **tipo de evento**, **reason code** e os **clientes com mais eventos**.
3. Interprete:
   | Sinal | Leitura |
   |---|---|
   | Reason **34** concentrado em poucos APs | Enlace fraco (frames sem ACK): AP em potência baixa, cobertura ou interferência |
   | Reason **15** (timeout no 4-way handshake) | Senha errada (PSK desatualizada no aparelho) ou RF muito ruim |
   | Um cliente com centenas de associações em poucas horas | Aparelho em loop (IoT, TV, sala de reunião, smartwatch): localizar e corrigir/bloquear |
   | Trocas de AP em menos de 60 s entre dois APs | Ping-pong: cliente entre dois APs sem um dominante |
   | Muitos eventos de RRM (canal/potência) no mesmo andar | RF instável: largura de canal alta, poucos canais livres |
4. Antes de culpar o Wi-Fi, verifique se a WAN da unidade está limpa no mesmo horário (skill de WAN).
5. **Boas práticas para recomendar** (sempre como recomendação manual; a ferramenta de mudança não altera Wi-Fi):
   - 20 MHz em áreas densas; potência mínima ~11 dBm no RF profile; bitrate mínimo 12 Mbps.
   - SSID corporativo em 5 GHz only; band steering nos demais.
   - Bridge mode quando a VLAN do SSID é a mesma em todos os APs (em vez de Layer 3 roaming).
   - Regra de traffic shaping com DSCP 46 para voz/vídeo no SSID.
   - Site survey quando o problema for cobertura entre andares ou salas.
6. Responda com: APs mais afetados, reason codes dominantes (com contagem), clientes problemáticos e o que fazer.
