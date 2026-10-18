# Segurança

Este projeto dá a um agente de IA acesso à API da sua rede e um caminho (com aprovação) para alterar configuração. Leve os pontos abaixo a sério.

## Modelo de ameaça e o que o template já faz

| Risco | Mitigação no template |
|---|---|
| O modelo "decide" alterar a rede | O agente não tem ferramenta de escrita. Ele só chama `solicitar_mudanca_uplink`, que registra um pedido. |
| Aprovação acidental (clique errado, scanner de e-mail) | O link do e-mail abre uma **página de confirmação**; os webhooks usam `ignoreBots`. Nada é aplicado sem *Confirmar*. |
| Alguém monta o link de aprovação | O `solicitacao_id` é **aleatório** (16 caracteres) e expira em **2h**. |
| A rede mudou entre o pedido e a aprovação | **Revalidação** antes de aplicar: config atual igual à registrada, WAN de destino ativa, perda até o hub principal < 2% nos últimos 30 min. |
| Chave de escrita exposta em vários nós | Credencial de escrita usada **apenas** no nó *Aplica mudança no Meraki*; todo o resto usa a credencial somente leitura. |
| Segredo commitado por engano | `scripts/configure.py check` + GitHub Action bloqueiam chaves, tokens, e-mails reais e IDs de credencial. |

## Recomendações de implantação

1. **Duas chaves Meraki.** Crie um admin de organização **read-only** para a chave de leitura. Para a chave de escrita, use um admin dedicado (conta de serviço) e restrinja o acesso dele às networks necessárias, se o seu modelo de permissões permitir.
2. **Restrição de IP da API.** Em *Organization > Settings*, habilite a restrição de IP para chamadas de API com os IPs de saída do seu n8n.
3. **Rotação.** Rotacione as chaves Meraki e o webhook do Google Chat periodicamente e **sempre** que aparecerem em chat, ticket, print ou commit.
4. **2FA** em todas as contas de administrador do Dashboard.
5. **Proteja a URL de aprovação.** Se o seu n8n é público, considere colocar o path `/webhook/<APPROVAL_WEBHOOK_PATH>` atrás de SSO (Cloudflare Access, IAP, proxy com OIDC). Assim só quem está logado na sua conta corporativa abre a página de confirmação.
6. **Endurecimento extra (roadmap):** assinar o link com HMAC (`id` + `decisao` + expiração com um segredo guardado no n8n) e conferir no webhook; manter uma lista de aprovadores e registrar quem confirmou.
7. **Logs.** A Data Table guarda cada pedido, decisão, revalidação e resultado. Exporte periodicamente se precisar de trilha de auditoria longa.
8. **Modelo de IA.** Os dados de rede (nomes de unidade, IPs públicos, operadoras) são enviados ao provedor do modelo. Se a sua política exigir, use um provedor dentro da sua nuvem (ex.: Vertex AI ou Azure OpenAI) com credencial própria.

## Antes de publicar uma alteração

```bash
python scripts/configure.py check            # procura segredos e dados de organização
python scripts/configure.py validate --dir workflows
```

Nunca faça commit de `config.json` nem da pasta `dist/` (ambos estão no `.gitignore`): eles contêm os seus valores reais.

## Reportando vulnerabilidades

Abra um *Security Advisory* privado no GitHub (aba **Security > Report a vulnerability**) em vez de uma issue pública.
