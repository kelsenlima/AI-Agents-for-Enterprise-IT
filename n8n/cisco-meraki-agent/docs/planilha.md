# Planilha de SLA

O agente e o relatório diário leem uma planilha do Google Sheets com três abas. Modelos prontos (com dados fictícios) em [`templates/`](../templates): crie uma planilha nova, importe cada CSV em uma aba com o **nome exato** abaixo e compartilhe a planilha (leitura) com o e-mail da *service account* usada na credencial do Google Sheets no n8n.

## Aba `SLA` (obrigatória)

| Coluna | Exemplo | Uso |
|---|---|---|
| `NOME` | `NORFRW001` | Nome do MX (como você identifica a caixa) |
| `LOCALIDADE` | `NORTE` | **Palavra que aparece no nome da network no Meraki** (ex.: network `Filial Norte - SP`). É assim que planilha e Meraki são casados |
| `ENDERECO` | `Rua Exemplo, 100` | Usado em textos de chamado |
| `PROVEDOR_WAN1` / `PROVEDOR_WAN2` | `Operadora A` | Operadora de cada link |
| `SLA_WAN1` / `SLA_WAN2` | `200` | **Banda contratada em Mbps** (base do % de uso e da checagem de capacidade) |
| `TIPO_WAN1` / `TIPO_WAN2` | `DEDICADO` ou `BANDA LARGA` | Dedicado tem SLA cobrável; banda larga é tratada com mais tolerância |
| `CIRCUITO_WANx` | `CIRC-0001` | Designação do circuito (a operadora pede ao abrir chamado) |
| `CONTATO_WANx` | `0800 000 0000` | Telefone/e-mail de suporte da operadora |
| `SLA_DISP_WANx` | `99.5` | Disponibilidade contratada em % (opcional) |
| `QUANTIDADE_COLABS` | `45` | Impacto por colaborador (opcional) |
| `HORARIO_FUNCIONAMENTO` | `09:00 ÀS 18:00` | O agente sugere janelas de mudança fora desse horário |

## Aba `Estado` (opcional)

Situação diária de cada WAN, gravada por um fluxo de monitoramento seu (não incluído na v1, veja o roadmap). Se estiver vazia, o agente usa só os dados da Meraki. Colunas: `NOME, LOCALIDADE, LB, PRIMARIO, AUTOVPN_AA, WAN1_SITUACAO, WAN1_DESDE, WAN1_MOTIVO, WAN2_SITUACAO, WAN2_DESDE, WAN2_MOTIVO, RECOMENDACAO, ATUALIZADO_EM`.

## Aba `Chamados` (opcional, recomendada)

Chamados abertos com as operadoras. O agente cita o protocolo quando o link continua ruim e avisa quando falta abrir chamado.

| Coluna | Exemplo |
|---|---|
| `NOME` | `NORFRW001` |
| `WAN` | `WAN1` |
| `PROVEDOR` | `Operadora A` |
| `PROTOCOLO` | `123456789` |
| `ABERTO_EM` | `17/10/2026` |
| `STATUS` | `ABERTO` ou `FECHADO` |
