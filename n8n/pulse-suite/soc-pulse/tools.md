# SOC Pulse: contrato das ferramentas

Todas as ferramentas são **somente leitura**. O SOC Pulse reaproveita ferramentas do Qualys Pulse e do Meraki Pulse.

| Ferramenta | Origem | Objetivo | Entradas principais | Saída |
|---|---|---|---|---|
| `inteligencia_ameacas` | Própria | Reputação de IP, domínio ou hash em fontes externas | `indicador`, `tipo` | Reputação, ASN, país, portas, classificação por fonte |
| `historico_chamados` | Própria | Precedentes e leitura de chamado por chave | `chave` ou `busca` (IP, host, tipo de alerta) | Chamados parecidos e como foram tratados |
| `pulse_por_host`, `deteccoes_atuais` | Qualys Pulse | Vulnerabilidades abertas do host alvo | `host` | Abertas por severidade e QIDs |
| `knowledgebase_qid`, `cve_nvd`, `epss_cve`, `cisa_kev` | Qualys Pulse | Detalhe e risco de exploração | `qid` ou `cve` | Dados oficiais com data |
| `consultar_inventario_enderecamento` | Meraki Pulse | Identificar se um IP privado é unidade ou nuvem | `ip` | Unidade/faixa correspondente |
| `diagnostico_avancado` | Meraki Pulse | Localizar cliente por IP/MAC e eventos | `tipo` (localizar_cliente, eventos), `alvo` | Unidade, porta/AP, último visto |
| `consultar_firewall` | Meraki Pulse | Saber se o IP já está bloqueado | `network`, `ip` | Regras que casam com o IP |

## `inteligencia_ameacas`: fontes sugeridas

| Fonte | Chave de API | Uso |
|---|---|---|
| Shodan InternetDB | Não | Portas e vulnerabilidades expostas de um IP |
| GreyNoise Community | Sim (gratuita) | Se o IP é ruído de internet ou alvo direcionado |
| AbuseIPDB | Sim (gratuita) | Denúncias de abuso |
| VirusTotal | Sim (gratuita) | Hash, domínio e IP |

Respeite os limites de uso de cada fonte e use cache para indicadores repetidos.

## `historico_chamados`

Use o sistema de chamados como base de conhecimento em modo leitura. Indexe por IP, host, tipo de alerta e resolução. O agente não comenta nem altera chamados.
