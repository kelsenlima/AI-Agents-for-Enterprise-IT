# Skill: Diagnóstico de links WAN e AutoVPN

**Quando usar:** Quando o usuário relatar lentidão, queda ou instabilidade em uma unidade.

## Passos

1. Consulte `consultar_qualidade_links` (uplinks_history e vpn_status) das últimas 24h e 7 dias.
2. Compare destinos da mesma WAN: se só um destino piora, é rota específica; se todos pioram, é a última milha ou a operadora.
3. Compare internet e túnel: internet boa com túnel ruim aponta para UDP/MTU na operadora ou para o hub.
4. Cruze com a banda contratada (`consultar_planilha_sla`) para descartar saturação.
5. Rode `verificar_wans_agora` e entregue a decisão de WAN.

## Entrega

Causa provável, evidência em números, decisão de WAN e chamado a abrir (se houver).
