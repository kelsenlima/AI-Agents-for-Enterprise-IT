# Meraki Pulse: contrato das ferramentas

Cada ferramenta é um workflow n8n chamado pelo agente. Credenciais de **leitura** e **escrita** da Meraki Dashboard API devem ser separadas.

| Ferramenta | Tipo | Objetivo | Entradas principais | Saída |
|---|---|---|---|---|
| `consultar_qualidade_links` | Leitura | Perda, latência e jitter por WAN e status do AutoVPN | `network`, `tipo` (uplinks_history, vpn_status, uso), `janela_horas` | Séries por WAN e destino, minutos ruins, picos de uso |
| `consultar_firewall` | Leitura | Regras atuais (organização/AutoVPN, MX L3/L7/entrada, port forwarding, NAT, SSID) | `network`, `secao` | Lista de regras normalizada |
| `consultar_planilha_sla` | Leitura | Banda contratada, horário de funcionamento, estado e chamados por unidade | `unidade` | Linha da unidade nas abas SLA, Estado e Chamados |
| `consultar_documentacao_meraki` | Leitura | Busca na documentação oficial | `pergunta` | Trechos com link da fonte |
| `consultar_inventario_enderecamento` | Leitura | Equipamentos, firmware, licenças, faixas em uso e próximo bloco livre | `tipo_consulta` (inventario, proximo_bloco, conflitos), `dispositivos` | Inventário ou bloco sugerido, com faixas reservadas excluídas |
| `consultar_logs_trafego` | Leitura | Eventos e tráfego por aplicação | `network`, `tipo` (eventos, trafego_aplicacoes), `janela_horas` | Eventos ou ranking de aplicações |
| `verificar_wans_agora` | Leitura | Foto atual das WANs e decisão sugerida | `network`, `modo = simular` | Estado de cada WAN e recomendação |
| `diagnostico_avancado` | Leitura | Hubs, túneis por unidade, ping de teste, localizar cliente, licenciamento | `tipo`, `network`, `alvo` | Resultado do diagnóstico |
| `backup_configuracao` | Leitura | Backup sob demanda e diferenças desde o último | `network`, `acao` (fazer, analisar) | Resumo do backup e mudanças |
| `solicitar_mudanca_uplink` | **Escrita com aprovação** | Abre solicitação de mudança (uplink, shaping, firewall) | `network`, `acao`, `parametros`, `motivo`, `configuracao_atual`, `configuracao_proposta`, `risco`, `como_desfazer`, `janela_sugerida` | `solicitacao_id`, status pendente e validade |
| `provisionar_nova_unidade` | **Escrita com aprovação** | Planejar, criar, diagnosticar e corrigir unidade (clonando a unidade modelo) | `acao` (planejar, criar, diagnosticar, corrigir), parâmetros da unidade | Plano, pendências ou ID do pedido |
| `restaurar_configuracao` | **Escrita com aprovação** | Restauração parcial ou total a partir de backup | `network`, `backup_id`, `secoes`, `modo` (simular, solicitar) | Tabela de diferenças ou ID do pedido |
| `gerar_link_associacao` | Escrita controlada | Gera link seguro para o aprovador informar seriais fora do chat | `network` | Confirmação de envio (nunca o serial) |
| `notificar_chat` | Escrita | Envia aviso para o canal da equipe | `mensagem` | Confirmação |

## Fluxo de aprovação (ferramentas de escrita)

1. O agente chama a ferramenta com o texto completo do pedido.
2. O workflow grava o pedido com ID aleatório e envia e-mail ao **aprovador 1** (primeira análise).
3. Com o aceite do aprovador 1, segue para o **aprovador 2** (aprovação final).
4. Após aprovar e confirmar, o workflow **revalida** a seção que será alterada. Se mudou, cancela.
5. Aplica, registra o resultado e notifica os dois aprovadores.

Pedidos expiram após `<validade>`. Duas ações na mesma seção da mesma unidade não podem ficar pendentes ao mesmo tempo.

## Rotinas agendadas que alimentam o agente

- **Vigia de WAN:** em horário comercial, confere as WANs de hora em hora e abre pedido de troca quando a principal está ruim e a reserva está boa.
- **Vigia de hubs:** de hora em hora, avisa no chat se um túnel de hub fica instável ou cai.
- **Relatório diário de links:** resumo por unidade no canal da equipe.
- **Alerta de falha:** avisa quando um workflow da suíte falha.
