# Survey Pulse · workflows

| Arquivo / File | O que faz / What it does |
|---|---|
| `survey-pulse-v1.8.json` | Formulário + Gemini (Vertex AI) + modelo de RF + relatório HTML interativo / Form + Gemini (Vertex AI) + RF model + interactive HTML report |

## Marcadores / Placeholders

| Marcador | Onde / Where | O que colocar / What to set |
|---|---|---|
| `<SEU_PROJETO_GCP>` | nó `Gemini - ler planta` (URL) | ID do projeto GCP com Vertex AI / GCP project ID with Vertex AI |
| `<SUA_CREDENCIAL>` | nó `Gemini - ler planta` | Credencial Google Service Account API / Google Service Account API credential |
| `LOGO` | nó `Montar relatório` | URL do seu logo ou vazio / your logo URL or empty |
| `ASSINATURA` | nó `Montar relatório` | Nome e cargo no rodapé do PDF / name and title in the PDF footer |
| `MODELO_IA` | nó `Preparar imagem` | Modelo Gemini (padrão `gemini-3.5-flash`) / Gemini model |

O workflow é importado **inativo** e sem credenciais. / Imported **inactive** and without credentials.
