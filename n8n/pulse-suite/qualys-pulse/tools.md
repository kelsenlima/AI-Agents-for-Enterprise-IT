# Qualys Pulse: contrato das ferramentas

Todas as ferramentas são **somente leitura**. Os dados vêm de uma coleta periódica da API do Qualys gravada em tabelas (n8n Data Tables, planilha ou banco).

| Ferramenta | Objetivo | Entradas principais | Saída |
|---|---|---|---|
| `kpis` | Indicadores estratégicos por data de coleta | `data` (opcional) | Totais por severidade, sev 4+5 da meta, índice de exposição, burn rate, MTTR, acima do SLA |
| `pulse_diario` | Fotografia consolidada por data | `data` | Totais por severidade, SO e ambiente |
| `pulse_por_host` | Situação de cada servidor | `host` ou `filtro` | Abertas por severidade, acima do SLA, último scan |
| `deteccoes_atuais` | Detecções abertas detalhadas | `host`, `severidade`, `qid` | QID, título, CVEs, primeira detecção, status |
| `knowledgebase_qid` | Detalhe do QID | `qid` | Título, CVEs, solução, flags (exploit, KEV, RCE) |
| `cve_nvd` | Descrição e CVSS oficiais | `cve` | Dados do NVD (NIST) |
| `epss_cve` | Probabilidade de exploração | `cve` | Score e percentil EPSS (FIRST), com data |
| `cisa_kev` | Exploração conhecida | `cve` | Se está no catálogo, data de inclusão, prazo e uso em ransomware |
| `coleta` (workflow) | Atualiza as tabelas a partir da API | nenhuma | Status da coleta. **Dispara só a pedido do usuário** |

## Modelo de dados sugerido

- `deteccoes`: data_coleta, host, ambiente, so, qid, severidade, status, primeira_deteccao, ultima_deteccao, acima_sla.
- `kpis_diarios`: data_coleta, sev1..sev5, meta_sev45, indice_exposicao, corrigidas, novas, reabertas, mttr_por_sev.
- `hosts`: host, ambiente, so, ultimo_scan, responsavel.

## Boas práticas

- Credencial da API do Qualys com perfil de leitura.
- Guarde histórico: a métrica de evolução depende de comparar coletas.
- Tags do Qualys organizadas por ambiente e responsável facilitam o escopo da meta.
