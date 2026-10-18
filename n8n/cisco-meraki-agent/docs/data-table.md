# Data Table `meraki_solicitacoes_mudanca`

O workflow 04 guarda cada pedido de mudança numa **Data Table** do n8n (menu *Data tables* no projeto). Crie uma tabela com esse nome e as colunas abaixo, **todas do tipo texto (string)**:

| Coluna | Conteúdo |
|---|---|
| `solicitacao_id` | ID aleatório do pedido (`MUD-AAAAMMDD-xxxxxxxxxxxxxxxx`) |
| `status` | `pendente`, `aplicado`, `rejeitado`, `expirada`, `expirada_sem_necessidade`, `bloqueada_revalidacao`, `substituida`, `erro_aplicacao` |
| `unidade` | Nome da network no Meraki |
| `network_id` | ID da network (`L_...` ou `N_...`) |
| `acao` | `load_balance`, `ativo_ativo` ou `wan_principal` |
| `valor` | `ativar`/`desativar` ou `wan1`/`wan2` |
| `config_antes` | JSON com `defaultUplink`, `loadBalancingEnabled`, `activeActiveAutoVpnEnabled` lidos no momento do pedido |
| `configuracao_atual` | Descrição em texto enviada pelo agente |
| `configuracao_proposta` | Descrição em texto enviada pelo agente |
| `motivo` | Motivo com números |
| `risco` | Risco da mudança |
| `como_desfazer` | Rollback |
| `janela_sugerida` | Janela recomendada |
| `expira_em` | Data/hora ISO de expiração (2h; 15 min em pedidos revalidados) |
| `solicitacao_origem` | ID do pedido original quando é uma revalidação |
| `revalidacao` | Resultado da revalidação (texto) |
| `resultado` | Resultado da aplicação ou motivo do encerramento |
| `decidido_em` | Data/hora da decisão |

Depois de criar, abra os nós de Data Table do workflow 04 e selecione a tabela (ou coloque o ID em `DATA_TABLE_ID` no `config.json` e rode o `render` de novo).

> As colunas `createdAt`/`updatedAt` são criadas pelo n8n automaticamente.
