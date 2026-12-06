# Skill: Diagnóstico de Wi-Fi Meraki MR

**Quando usar:** Reclamações de Wi-Fi lento, desconexões ou cobertura ruim.

## Passos

1. Liste APs da unidade, status e firmware (`consultar_inventario_enderecamento`).
2. Veja eventos wireless (`consultar_logs_trafego`, tipo eventos): falhas de associação, DHCP, autenticação.
3. Verifique taxa mínima, banda (2,4/5/6 GHz), canalização e potência na documentação oficial.
4. Separe problema de rádio de problema de WAN antes de concluir.

## Entrega

Causa provável e ajuste recomendado por AP ou SSID.
