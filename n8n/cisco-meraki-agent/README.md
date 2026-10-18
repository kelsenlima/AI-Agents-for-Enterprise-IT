<p align="center">
  <img src="docs/img/banner.svg" alt="Agente Meraki ITOps para n8n" width="100%">
</p>

<p align="center">
  <img alt="n8n" src="https://img.shields.io/badge/n8n-Agents-EA4B71?logo=n8n&logoColor=white">
  <img alt="Cisco Meraki" src="https://img.shields.io/badge/Cisco-Meraki%20MX%20%7C%20MR-67B346?logo=cisco&logoColor=white">
  <img alt="Google Workspace" src="https://img.shields.io/badge/Google-Sheets%20%7C%20Chat%20%7C%20Gmail-1A73E8?logo=google&logoColor=white">
  <img alt="Licença MIT" src="https://img.shields.io/badge/licen%C3%A7a-MIT-blue">
  <img alt="Idioma" src="https://img.shields.io/badge/idioma-pt--BR-green">
</p>

Um **agente de IA para operações de rede Cisco Meraki**, construído no **n8n**, que lê os dados reais da Dashboard API, cruza com a sua planilha de SLA, explica **com números** o que está acontecendo com cada link e só **propõe** mudanças de uplink. Quem aplica é um workflow separado, **depois de aprovação humana por e-mail e de uma revalidação automática**.

> Nasceu para resolver um problema real: dezenas de unidades com dois links cada, reclamações de "internet lenta" e a pergunta de sempre: *é a operadora, é o túnel, é o Wi-Fi ou é consumo nosso?*

---

## Sumário

- [O que ele faz](#o-que-ele-faz)
- [Arquitetura](#arquitetura)
- [Exemplos](#exemplos)
- [Conteúdo do repositório](#conteúdo-do-repositório)
- [Pré-requisitos](#pré-requisitos)
- [Instalação passo a passo](#instalação-passo-a-passo)
- [Marcadores de configuração](#marcadores-de-configuração)
- [Como o agente raciocina](#como-o-agente-raciocina)
- [Segurança](#segurança)
- [Custos e limites](#custos-e-limites)
- [Personalização](#personalização)
- [Solução de problemas](#solução-de-problemas)
- [Roadmap](#roadmap)
- [Contribuindo](#contribuindo)
- [English summary](#english-summary)

---

## O que ele faz

| | |
|---|---|
| 🔎 **Diagnóstico com evidência** | Minutos ruins por WAN e destino, piores janelas, perda e latência do túnel AutoVPN até cada hub, quedas e failovers, uso × banda contratada. Toda conclusão vem com o número que a sustenta. |
| 🧭 **Separa as causas** | Última milha, rede da operadora, rota específica, MTU/UDP no túnel, saturação por consumo próprio, problema no hub (vMX) ou problema de Wi-Fi/cliente. |
| 🗓️ **Relatório diário no Google Chat** | Cada unidade classificada como 🔴 RUIM, 🟡 ATENÇÃO, 🟢 OK ou ⚪ SEM DADOS, com o porquê e o que fazer. Só detalha quem precisa de atenção. |
| 📒 **Contexto de negócio** | Lê banda contratada, operadora, circuito, horário de funcionamento e chamados abertos numa planilha do Google Sheets. |
| ✅ **Mudanças com humano no circuito** | Load balance, WAN principal e AutoVPN ativo-ativo. Uma unidade + uma ação por pedido, e-mail com Aprovar/Rejeitar, página de Confirmar, revalidação e só então aplicação. |
| 📶 **Wi-Fi MR** | Reason codes, aparelhos em loop, ping-pong de roaming e boas práticas de RF. |

## Arquitetura

<p align="center"><img src="docs/img/arquitetura.svg" alt="Arquitetura" width="100%"></p>

| Peça | Arquivo | Papel |
|---|---|---|
| Agente | `agent/agente-meraki-itops.json` | n8n Agent com instruções, 4 ferramentas e 3 skills |
| Workflow 01 | `workflows/01-meraki-consultar-qualidade-links.json` | Ferramenta **somente leitura** da Meraki API (8 tipos de consulta) |
| Workflow 02 | `workflows/02-meraki-consultar-planilha-sla.json` | Ferramenta **somente leitura** da planilha (SLA, Estado, Chamados) |
| Workflow 03 | `workflows/03-meraki-relatorio-diario-links.json` | Relatório diário agendado → Google Chat |
| Workflow 04 | `workflows/04-meraki-solicitar-mudanca-uplink.json` | Aprovação humana, revalidação e **única escrita** no Meraki |

### Fluxo de aprovação

<p align="center"><img src="docs/img/fluxo-aprovacao.svg" alt="Fluxo de aprovação" width="100%"></p>

## Exemplos

<table>
<tr>
<td width="55%"><img src="docs/img/exemplo-relatorio-chat.svg" alt="Relatório diário no Google Chat"></td>
<td width="45%"><img src="docs/img/exemplo-email-aprovacao.svg" alt="E-mail de aprovação"></td>
</tr>
</table>

**Conversa com o agente** (dados fictícios):

> **Você:** Como está a Filial Norte? O pessoal reclamou de lentidão ontem à tarde.
>
> **Agente:** 🔴 **Filial Norte: WAN1 ruim, problema da operadora.**
>
> | WAN | Operadora | Contratado | Minutos ruins (24h) | Perda média / máx | Túnel até o vMX GCP | Pico de uso |
> |---|---|---|---|---|---|---|
> | WAN1 | Operadora A | 200 Mbps | 46 | 3,2% / 7,8% | 2,9% | 118 Mbps (59%) |
> | WAN2 | Operadora B | 100 Mbps | 0 | 0,0% / 0,4% | 0,1% | 64 Mbps (64%) |
>
> A perda aparece **em todos os destinos** pela WAN1 (8.8.8.8 e 9.9.9.9), com a pior janela entre 14:10 e 14:52 (11:10–11:52 UTC), e o link estava abaixo de 60% de uso. Isso aponta para a rede da operadora, não para consumo próprio. Não há chamado aberto na aba Chamados para essa WAN.
>
> **O que fazer:** 1) abrir chamado com a Operadora A (texto abaixo); 2) se quiser proteger a unidade até lá, posso pedir **WAN2 como principal**: o pico de uso (64 Mbps) cabe nos 100 Mbps da WAN2. A mudança vai para aprovação por e-mail e é revalidada antes de aplicar.

## Conteúdo do repositório

```
.
├── agent/
│   ├── agente-meraki-itops.json      # definição do agente (n8n Agents)
│   └── skills/                       # conteúdo dos 3 skills, para colar no editor do agente
├── workflows/                        # 4 workflows com marcadores __ASSIM__ e notas (sticky notes)
├── templates/                        # modelos das abas da planilha (CSV com dados fictícios)
├── docs/
│   ├── planilha.md                   # colunas da planilha e como casar com o Meraki
│   ├── data-table.md                 # schema da Data Table de solicitações
│   └── img/                          # diagramas usados neste README
├── scripts/configure.py              # render / check / validate
├── config.example.json               # tudo o que é específico da sua organização
└── SECURITY.md · CONTRIBUTING.md · CHANGELOG.md

# na raiz do repositório ai-agent: LICENSE e .github/workflows/n8n-cisco-meraki-agent.yml
# (bloqueia PR com segredo ou JSON/JS inválido nesta pasta)
```

## Pré-requisitos

| Item | Detalhe |
|---|---|
| **n8n** | Versão recente com **Agents** e **Data Tables** (cloud ou self-hosted). A URL do n8n precisa ser acessível pelo navegador do aprovador (os links do e-mail apontam para um webhook). |
| **Cisco Meraki** | Organização com MX (e MR, para o diagnóstico de Wi-Fi). **Duas chaves de API**: uma de um admin **somente leitura** e outra de um admin com escrita, usada só no nó que aplica a mudança. |
| **Connectivity monitoring** | Destinos configurados em *Security & SD-WAN > SD-WAN & traffic shaping > Uplink statistics* (ex.: `8.8.8.8` e `9.9.9.9`). O histórico da API só existe para esses destinos. |
| **Google Sheets** | Planilha com as abas `SLA`, `Estado` e `Chamados` e uma *service account* com acesso de leitura. |
| **Gmail** | Credencial OAuth2 da conta que envia o e-mail de aprovação. |
| **Google Chat** | Webhook de entrada no espaço da equipe (*Apps e integrações > Webhooks*). |
| **Modelo de IA** | Qualquer modelo com bom uso de ferramentas. O template vem com Claude Sonnet via créditos do n8n; troque no editor do agente. |
| **Python 3.8+** | Só para o `scripts/configure.py` (sem dependências). Node.js é opcional, para validar o JavaScript dos nós. |

## Instalação passo a passo

### 1. Clone e configure

```bash
git clone https://github.com/<seu-usuario>/ai-agent.git
cd ai-agent/n8n/cisco-meraki-agent
cp config.example.json config.json   # config.json está no .gitignore
```

Preencha o `config.json` (ID da organização, URL do n8n, e-mails, webhook do Google Chat, ID da planilha, hubs e exceções). Veja [Marcadores](#marcadores-de-configuração).

### 2. Crie as credenciais no n8n

| Nome sugerido | Tipo | Usada em |
|---|---|---|
| `Meraki API (leitura)` | Cisco Meraki API | Workflows 01 e 04 (leituras) |
| `Meraki API (escrita)` | Cisco Meraki API | **Só** no nó *Aplica mudança no Meraki* (workflow 04) |
| `Google Sheets (service account)` | Google Service Account | Workflow 02 |
| `Gmail OAuth2 (remetente)` | Gmail OAuth2 | Workflow 04 |

### 3. Prepare a planilha e a Data Table

- Planilha: importe os CSVs de [`templates/`](templates) nas abas `SLA`, `Estado` e `Chamados` ([detalhes](docs/planilha.md)).
- Data Table: crie `meraki_solicitacoes_mudanca` com as colunas de [`docs/data-table.md`](docs/data-table.md).

### 4. Gere os arquivos e importe na ordem certa

```bash
python scripts/configure.py render      # gera dist/ e lista o que ainda falta
```

Importe em *Workflows > Import from file*, **nesta ordem** (os de cima são chamados pelos de baixo):

1. `dist/workflows/01-meraki-consultar-qualidade-links.json`
2. `dist/workflows/02-meraki-consultar-planilha-sla.json`
3. `dist/workflows/04-meraki-solicitar-mudanca-uplink.json`
4. `dist/workflows/03-meraki-relatorio-diario-links.json`

Copie o **ID** de cada workflow (está na URL: `.../workflow/<ID>`) para `WORKFLOW_IDS` no `config.json`, rode o `render` de novo e reimporte o 03 e o 04. Se preferir, abra os nós *Execute Workflow* e escolha o workflow na lista.

### 5. Credenciais e ativação

Abra cada nó com credencial em vermelho e selecione a credencial do passo 2. **Ative** o 04 (por causa dos webhooks de aprovação) e o 03 (por causa do agendamento). O 01 e o 02 são chamados por outros e não precisam estar ativos.

### 6. Crie o agente

- Importe `dist/agent/agente-meraki-itops.json` no editor de Agents (ou crie um agente novo e cole as **instruções** e as **ferramentas** do arquivo).
- Em **Skills > Add skill**, crie os 3 skills com o conteúdo de [`agent/skills/`](agent/skills).
- Escolha o **modelo** e confira se as 3 ferramentas de workflow apontam para os workflows importados.

### 7. Teste antes de publicar

No **Test agent**, pergunte algo cuja resposta você já conhece:

- *"Como está a unidade X nas últimas 24h?"* — os números devem bater com o Dashboard.
- *"Quais unidades têm perda no túnel até o hub principal?"*
- *"Envie no Google Chat: teste do agente"* — deve chegar no espaço.
- *"Proponha desativar o load balance da unidade X"* — deve chegar o e-mail. **Rejeite** para testar o caminho sem aplicar.

Depois, rode o 03 manualmente (*Execute workflow*) e confira o relatório no Chat.

## Marcadores de configuração

O `render` troca todos eles a partir do `config.json`. Se preferir editar à mão, use *buscar e substituir* nos JSON antes de importar.

| Marcador | Onde aparece | Exemplo |
|---|---|---|
| `__MERAKI_ORG_ID__` | 01, 04 | `123456` |
| `__ORG_NAME__` | agente | `Minha Empresa` |
| `__TIMEZONE__` | 03, 04, agente | `America/Sao_Paulo` |
| `__N8N_BASE_URL__` / `__APPROVAL_WEBHOOK_PATH__` | 04 | `https://n8n.exemplo.com` / `meraki-aprovacao` |
| `__APPROVER_EMAIL__`, `__SENDER_EMAIL__`, `__SENDER_NAME__` | 04, agente | `aprovador@exemplo.com` |
| `__LOGO_IMG__` | 04 (e-mail e páginas) | gerado a partir de `LOGO_URL` (vazio = sem logo) |
| `__GOOGLE_CHAT_WEBHOOK_URL__` | 03, agente | `https://chat.googleapis.com/v1/spaces/...` |
| `__GOOGLE_SHEET_ID__` | 02 | ID da planilha |
| `__PRIMARY_HUB_LABEL__` / `_SHORT__` / `_REGEX__` | 03, 04, agente | `vMX GCP` / `GCP` / `google\|gcp` |
| `__SECONDARY_HUB_LABEL__` / `_SHORT__` / `_REGEX__` | 03, agente | `vMX Azure` / `Azure` / `azure` (sem hub secundário: `(?!x)x`) |
| `__IGNORED_NETWORKS__` | 03, agente | `["laboratorio", "datacenter"]` |
| `__IGNORED_DESTINATIONS__` | 03, agente | `["192.0.2.10"]` (ex.: IP de heartbeat de HA) |
| `__DATA_TABLE_ID__` | 04 | vazio = escolher na lista |
| `__WF_ID_*__` | 03, 04, agente | IDs dos workflows importados |
| `__CRED_*_ID__` | 01, 02, 04 | vazio = escolher a credencial no nó |

### Hubs: principal × secundário

- **Principal:** onde está o workload que importa (servidores, AD, ERP). A qualidade do túnel de cada unidade até ele **define o status** da unidade e é o critério da revalidação (perda < 2% em 30 min).
- **Secundário:** é monitorado e reportado à parte ("corrigir o hub"), mas **não** rebaixa as unidades nem justifica mudança de uplink.
- O casamento é feito pelo **nome do peer AutoVPN** com a regex configurada.

### Exceções

- `IGNORED_NETWORKS`: networks que não são unidades (laboratório, datacenter, hubs de terceiros).
- `IGNORED_DESTINATIONS`: destinos de *Connectivity monitoring* que não representam a internet. Exemplo clássico: um par de MX em HA com a VLAN de heartbeat em uma faixa pública (como `1.1.1.0/30`): ali o `1.1.1.1` **não** é a Cloudflare.

## Como o agente raciocina

| Padrão nos dados | Conclusão |
|---|---|
| Perda em **todos** os destinos da mesma WAN | Última milha / operadora → chamado |
| Perda só para **um** destino | Rota ou destino específico |
| Perda nas **duas** WANs para o mesmo destino, no mesmo horário | Lado do destino, não os links |
| Internet limpa, perda **só no túnel** | MTU/fragmentação ou UDP tratado pela operadora |
| Perda junto com uso > 80% do contratado | Saturação por consumo próprio |
| Um hub com perda vista de **muitas** unidades pelas duas WANs | Problema no hub (instância, CPU, MTU, saída de internet) |
| Reason 34 / 15 / centenas de associações de um cliente | Enlace fraco / senha errada / aparelho em loop (Wi-Fi) |

E **nunca**:
- move tráfego para um link que não comporta o pico de uso;
- propõe mudança sem contar minutos ruins, túnel e quedas do mesmo período;
- trata o speed test do MX como prova de SLA (ele mede até a nuvem Meraki).

## Segurança

Resumo do que já vem no template (detalhes e endurecimento em [SECURITY.md](SECURITY.md)):

- O agente só tem ferramentas de **leitura**. A escrita existe apenas no nó *Aplica mudança no Meraki*, com credencial própria.
- O pedido tem **ID aleatório**, expira em **2h**, exige **Confirmar** numa página (o clique no e-mail não aplica nada) e passa por **revalidação** (config igual, WAN ativa, perda até o hub < 2%).
- Os webhooks ignoram robôs (scanners de link em e-mail não confirmam nada).
- `python scripts/configure.py check` e o GitHub Action bloqueiam commit com chave, token, e-mail real ou ID de credencial.

> ⚠️ O webhook do Google Chat e as chaves da Meraki são segredos. Se algum já foi exposto (chat, ticket, commit), **revogue e gere outro**.

## Custos e limites

- **Meraki API:** limite de ~10 requisições/s por organização. O relatório diário consulta todas as networks de uma vez; em organizações grandes, espalhe o horário ou aumente o intervalo entre lotes nos nós HTTP.
- **Modelo de IA:** cada pergunta faz de 3 a 8 chamadas de ferramenta. O *prompt caching* do agente vem ligado para reduzir custo das instruções longas.
- **Histórico:** `uplinks_history` aceita até 31 dias (resolução de 60 s até 48h e 600 s acima disso).

## Personalização

- **Outro canal de notificação:** troque o nó HTTP do Google Chat por Microsoft Teams (Incoming Webhook), Slack ou Telegram. O texto já vem em markdown simples.
- **Outro aprovador / vários aprovadores:** ajuste o nó *Monta e-mail de aprovação* (uma lista em `To:` ou um grupo do Google).
- **Chamados automáticos:** acrescente uma ferramenta de Jira/ServiceNow/ClickUp ao agente para registrar o texto do chamado que ele já monta.
- **Idioma:** instruções, skills e mensagens estão em pt-BR; traduza `agent/` e os textos dos nós Code.

## Solução de problemas

| Sintoma | Causa provável |
|---|---|
| `uplinks_history` vem sem dados | O destino não está em *Uplink statistics* da network, ou o período passa de 31 dias |
| "Nenhuma linha da aba SLA corresponde" | `LOCALIDADE` não é uma palavra do nome da network no Meraki |
| Link do e-mail dá 404 | Workflow 04 inativo, `__N8N_BASE_URL__` errado ou path do webhook diferente |
| Mudança sempre `bloqueada_revalidacao` | Perda real acima de 2% até o hub, regex do hub principal não casa com o nome do peer, ou a config mudou entre o pedido e a confirmação |
| Execute Workflow "workflow not found" | IDs de `WORKFLOW_IDS` errados: reselecione nos nós ou rode o `render` de novo |
| 429 da Meraki | Limite de requisições: aumente `batchInterval` nos nós HTTP ou mude o horário do relatório |

## Roadmap

- [ ] Workflow de monitoramento que grava a aba **Estado** (situação diária, desde quando, recomendação)
- [ ] Token assinado (HMAC) no link de aprovação e lista de aprovadores
- [ ] Ferramenta de Wi-Fi com RF profile e utilização de canal por AP
- [ ] Ferramenta de chamados (Jira / ServiceNow) e cobrança automática após N dias
- [ ] Suporte a Microsoft Teams e Slack como canal padrão
- [ ] Versão em inglês dos prompts e skills

## Contribuindo

Pull requests são bem-vindos. Antes de abrir: exporte o workflow, troque tudo o que for da sua organização por marcadores e rode:

```bash
python scripts/configure.py check
python scripts/configure.py validate --dir workflows
```

Veja [CONTRIBUTING.md](CONTRIBUTING.md).

## Licença

[MIT](../../LICENSE). Projeto da comunidade, **sem vínculo com a Cisco, o Google ou o n8n**. Meraki, Cisco, Google Workspace e n8n são marcas de seus respectivos donos.

---

## English summary

**Meraki ITOps Agent** is an n8n AI agent for Cisco Meraki networks. It reads uplink loss/latency history, AutoVPN tunnel quality, appliance events, uplink usage and Wi-Fi events through the Meraki Dashboard API, joins them with a Google Sheets SLA table (contracted bandwidth, ISP, business hours, open tickets) and explains each site's health **with numbers**. A scheduled workflow posts a daily status report to Google Chat. The agent can **propose** uplink changes (load balancing, primary WAN, active-active AutoVPN), but only a separate workflow applies them, **after email approval, an explicit confirmation step and an automatic re-validation**. All org-specific values are placeholders filled by `scripts/configure.py render`. Prompts and messages are in Brazilian Portuguese; translations are welcome.
