# Skill: Proposta de mudança de uplink

**Nome:** Proposta de mudança de uplink

**Descrição (quando usar):** Antes de recomendar ou submeter qualquer mudança de load balance, WAN principal ou AutoVPN ativo-ativo.

## Instruções

1. **Só proponha com evidência do mesmo período** (mínimo 24h):
   - minutos ruins por WAN (`uplinks_history`);
   - perda do túnel de cada WAN até o **hub principal** (`vpn_status`);
   - quedas e failovers (`appliance_events`);
   - pico de uso (`uplinks_usage`) e banda contratada (`SLA_WANx` na planilha).
2. **Escolha a ação** (uma por chamada):
   | Situação | Ação |
   |---|---|
   | Uma WAN ruim e a outra boa, com load balance ativo | `load_balance = desativar` |
   | WAN principal ruim, a outra boa **e com capacidade para o pico** | `wan_principal = wan1/wan2` |
   | Túnel ruim só por uma WAN, com ativo-ativo ligado | `ativo_ativo = desativar` |
   | Link isolado voltou a ficar bom por vários dias | Ação inversa (reativar), com a mesma evidência |
3. **Bloqueios (não submeter):**
   - A WAN de destino não comporta o pico de uso da unidade.
   - As duas WANs estão ruins (é chamado de operadora, não mudança).
   - Unidade com um único link.
   - O problema está no hub ou no destino, não no link da unidade.
4. **Chame `solicitar_mudanca_uplink`** com:
   - `unidade`: nome **exato** da network no Meraki;
   - `acao` + `valor`;
   - `configuracao_atual` e `configuracao_proposta` em texto;
   - `motivo` com números (minutos ruins, perda, túnel, quedas, uso × contratado);
   - `risco` (ex.: "sem redundância de saída até reverter");
   - `como_desfazer` (a ação inversa);
   - `janela_sugerida` fora do `HORARIO_FUNCIONAMENTO` da unidade (lembrando que o pedido expira em 2h).
5. **Depois de submeter**, informe o `solicitacao_id`, que o pedido está **pendente de aprovação por e-mail**, que vale 2h e que haverá **revalidação** antes de aplicar. Nunca diga que foi aplicado.
6. **Fora do escopo da ferramenta** (apresentar só como recomendação manual): failover/failback Immediate × Graceful, uplink bandwidth, traffic shaping, regras de SD-WAN, Wi-Fi.
