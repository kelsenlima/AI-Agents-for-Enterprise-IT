# Survey Pulse

> Parte da / Part of [Pulse Suite](../) · v1.8 · release [v2.4.0](https://github.com/kelsenlima/AI-Agents-for-Enterprise-IT/releases/tag/v2.4.0)

> 🇧🇷 [Português](#português) · 🇺🇸 [English](#english)

![Survey Pulse: da planta baixa ao site survey em um minuto](docs/img/survey-pulse-capa.png)

---

## Português

**Site survey preditivo de Wi-Fi a partir da planta baixa.** Você envia a imagem da planta num formulário do n8n, o Gemini (Vertex AI) lê paredes, ambientes e ocupação, um modelo de RF escolhe quantidade, posição e canais das antenas Cisco Meraki, e o formulário devolve um relatório HTML interativo no estilo Ekahau. Leva cerca de um minuto.

![Mapa de calor do relatório de exemplo](docs/img/survey-pulse-mapa-calor.png)

> Quer ver antes de importar? Baixe o [relatório de exemplo](exemplo/relatorio-exemplo.html) e abra no navegador. Ele foi gerado por este workflow a partir da [planta de exemplo](exemplo/planta-exemplo.png).

### O que ele entrega

| | |
|---|---|
| **Quantidade e posição das antenas** | Cobertura (sinal mínimo em 95% da área) **e** capacidade (airtime e clientes por antena), o que exigir mais |
| **Bandas** | Dual-band 2,4 + 5 GHz, tri-band com 6 GHz (Wi-Fi 6E/7), só 5 GHz ou só 2,4 GHz |
| **Canais** | Plano de canais 20/40 MHz em 5 GHz, 80 MHz em 6 GHz e quais rádios 2,4 GHz ficam ligados |
| **Visualizações** | Sinal primário e secundário, SNR, taxa de dados, sobreposição de canal, antenas audíveis, capacidade e antena selecionada |
| **Requisitos** | Aprovado/reprovado por banda, com ajuda (ⓘ) em cada critério |
| **Interação** | Arrastar, adicionar e remover antenas, trocar canal e ligar o rádio 2,4 por antena, valor no cursor, exportar CSV |
| **Link de internet** | Download e upload recomendados a partir das pessoas e do perfil de uso |
| **Meraki** | Recomendações de RF profile e modelos CW91xx (Wi-Fi 7/6E) e MR (Wi-Fi 6/6E) |
| **PDF** | Ctrl+P gera o PDF com sua assinatura no rodapé de todas as páginas |

![Visualizações do relatório](docs/img/survey-pulse-visualizacoes.png)

### Como funciona

![Fluxo do Survey Pulse](docs/img/survey-pulse-fluxo.png)

| Nó | O que faz |
|---|---|
| `Formulário Survey` | Recebe unidade, planta (PNG/JPG até 7 MB), área do andar, pessoas, perfil de uso, banda, tipo de ambiente, modelo de AP e sinal mínimo |
| `Configuração 5 GHz` | Só aparece se a banda usa 5 GHz: largura de canal 20 ou 40 MHz |
| `Preparar imagem` | Valida a imagem, lê as dimensões e monta o prompt com **schema JSON** para o Gemini |
| `Gemini - ler planta` | Chama o Gemini no Vertex AI e recebe contorno, ambientes com ocupantes e paredes com material |
| `Calcular posições` | Converte para metros, simula o sinal (perda log-distância + perda por parede), posiciona as antenas e define canais |
| `Montar relatório` | Gera o HTML interativo (mapa de calor calculado no navegador) |
| `Entregar relatório` | Devolve o arquivo HTML na tela final do formulário |

**Modelo de RF, em resumo:** perda log-distância com expoente por tipo de ambiente, perda por parede cruzada (drywall 4 dB, vidro 3 dB, alvenaria 12 dB, concreto 15 dB em 5 GHz), EIRP de planejamento por modelo de AP, alvo de -67 dBm (voz e vídeo, com segundo sinal para roaming) ou -70 dBm (só dados) e capacidade por airtime com até 50% de ocupação por rádio. Todos os parâmetros ficam no topo do nó `Calcular posições`.

### Pré-requisitos

- n8n (Cloud ou self-hosted) com nós Form
- Projeto no Google Cloud com Vertex AI habilitado
- Service account com acesso ao Vertex AI e credencial **Google Service Account API** no n8n

### Como instalar

1. Importe [`workflows/survey-pulse-v1.8.json`](workflows/survey-pulse-v1.8.json) no n8n.
2. No nó **Gemini - ler planta**, troque `<SEU_PROJETO_GCP>` pelo ID do seu projeto e selecione a credencial.
3. Opcional: no nó **Montar relatório**, preencha `LOGO` (URL do seu logo) e `ASSINATURA` (seu nome e cargo).
4. Opcional: ajuste o modelo do Gemini (`MODELO_IA`, no nó **Preparar imagem**) e os parâmetros de RF (nó **Calcular posições**).
5. Ative o workflow e abra a URL de produção do formulário.

### Governança e limites

- **Não altera nada no Meraki.** Aplicar a planta e posicionar os APs no Dashboard fica com o [Meraki Pulse](../meraki-pulse/), com aprovação humana.
- **É preditivo.** Ajuda a planejar, orçar e discutir antes da obra. Não substitui a validação com medição no local depois da instalação.
- **A escala manda em tudo.** A área (ou a largura) informada define as distâncias. Escala errada, cobertura errada.
- **Leitura da planta tem limite.** Plantas muito poluídas ou de baixa resolução podem perder paredes. O relatório mostra as observações do Gemini e permite ajustar as antenas à mão.

### O que evoluiu até a v1.8

| Versão | O que mudou |
|---|---|
| v1.1 | Orçamento de processamento e pausas, para rodar bem no n8n Cloud |
| v1.2 | Conferência da escala pela área e pelas cotas da planta |
| v1.3 | Pessoas contadas na própria planta e escala pelo andar |
| v1.4 | Capacidade por airtime e clientes por antena, perfil de uso, largura de canal e plano 20/40 MHz |
| Até a v1.8 | Tri-band com 6 GHz, plano de rádios 2,4 GHz, visualizações no estilo Ekahau, requisitos por banda, antenas arrastáveis, link recomendado e PDF assinado |

---

## English

**Predictive Wi-Fi site survey from a floor plan.** Upload the floor plan image through an n8n form; Gemini (Vertex AI) reads walls, rooms and occupancy; an RF model chooses how many Cisco Meraki access points are needed, where they go and which channels they use; the form returns an interactive, Ekahau-style HTML report in about a minute.

- **Coverage and capacity:** minimum signal over 95% of the area plus airtime and clients per AP, whichever needs more.
- **Bands:** dual-band 2.4 + 5 GHz, tri-band with 6 GHz (Wi-Fi 6E/7), 5 GHz only or 2.4 GHz only, with a channel plan.
- **Interactive report:** primary/secondary signal, SNR, data rate, channel overlap, APs heard, capacity, pass/fail requirements, draggable APs, CSV export and a signed PDF.
- **Recommended internet link** sized from people and usage profile.

**Install:** import [`workflows/survey-pulse-v1.8.json`](workflows/survey-pulse-v1.8.json), replace `<SEU_PROJETO_GCP>` with your GCP project ID in the **Gemini - ler planta** node, select a Google Service Account credential with Vertex AI access, optionally set `LOGO` and `ASSINATURA` in **Montar relatório**, then activate the workflow.

**Governance:** it never changes Meraki. Applying the plan in the Dashboard belongs to [Meraki Pulse](../meraki-pulse/), behind human approval. It is a *predictive* survey: great for planning and budgeting, not a replacement for an on-site validation survey.

Try it first: download the [sample report](exemplo/relatorio-exemplo.html), generated by this workflow from the [sample floor plan](exemplo/planta-exemplo.png).

---

Kelsen Lima · Governed AI. Measurable Impact. · [planningit.wordpress.com](https://planningit.wordpress.com) · [LinkedIn](https://www.linkedin.com/in/kelsenlima)
