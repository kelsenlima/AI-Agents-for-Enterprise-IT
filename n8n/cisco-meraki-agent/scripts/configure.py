#!/usr/bin/env python3
"""
configure.py - prepara os templates do n8n-meraki-agent para a SUA organização.

Comandos
  python scripts/configure.py render   [--config config.json] [--out dist]
        Lê config.json, troca os marcadores __ASSIM__ em workflows/ e agent/ e grava em dist/
        os arquivos prontos para importar no n8n.

  python scripts/configure.py check    [caminhos...]
        Procura segredos e dados de organização (chaves, webhooks, e-mails, IDs de credencial).
        Use antes de cada commit; o GitHub Action do repositório roda este comando.

  python scripts/configure.py validate [--dir dist]
        Confere o JSON e, se o Node.js estiver instalado, a sintaxe de todos os nós Code.

Sem dependências além do Python 3.8+.
"""
import argparse, copy, json, os, re, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLACEHOLDER = re.compile(r"__([A-Z0-9_]+)__")
# marcadores que pertencem ao próprio n8n e nunca devem ser trocados
RESERVED = {"AI_GATEWAY_MANAGED"}

REQUIRED = ["MERAKI_ORG_ID", "ORG_NAME", "TIMEZONE", "N8N_BASE_URL", "APPROVAL_WEBHOOK_PATH",
            "APPROVER_EMAIL", "SENDER_EMAIL", "SENDER_NAME", "GOOGLE_CHAT_WEBHOOK_URL", "GOOGLE_SHEET_ID",
            "PRIMARY_HUB_LABEL", "PRIMARY_HUB_SHORT", "PRIMARY_HUB_REGEX",
            "SECONDARY_HUB_LABEL", "SECONDARY_HUB_SHORT", "SECONDARY_HUB_REGEX"]
LISTS = ["IGNORED_NETWORKS", "IGNORED_DESTINATIONS"]
WF_IDS = {"WF_ID_CONSULTAR_LINKS": "consultar_links", "WF_ID_PLANILHA_SLA": "planilha_sla",
          "WF_ID_SOLICITAR_MUDANCA": "solicitar_mudanca", "WF_ID_RELATORIO_DIARIO": "relatorio_diario"}
CRED_IDS = {"CRED_MERAKI_READ_ID": "meraki_leitura", "CRED_MERAKI_WRITE_ID": "meraki_escrita",
            "CRED_GMAIL_ID": "gmail", "CRED_GSHEETS_ID": "google_sheets"}


# ------------------------------------------------------------------ render
def load_config(path):
    if not os.path.exists(path):
        sys.exit(f"Arquivo {path} não encontrado. Copie config.example.json para config.json e preencha.")
    with open(path, encoding="utf-8") as fh:
        cfg = json.load(fh)
    falta = [k for k in REQUIRED if not str(cfg.get(k, "")).strip()]
    if falta:
        sys.exit("Preencha no config.json: " + ", ".join(falta))
    if "XXXX" in cfg["GOOGLE_CHAT_WEBHOOK_URL"] or "seu-n8n" in cfg["N8N_BASE_URL"]:
        sys.exit("config.json ainda tem valores de exemplo (GOOGLE_CHAT_WEBHOOK_URL / N8N_BASE_URL).")
    for r in ("PRIMARY_HUB_REGEX", "SECONDARY_HUB_REGEX"):
        try:
            re.compile(cfg[r])
        except re.error as e:
            sys.exit(f"{r} não é uma expressão regular válida: {e}")
    cfg["N8N_BASE_URL"] = cfg["N8N_BASE_URL"].rstrip("/")
    return cfg


def values_for(cfg, is_agent):
    v = {k: str(cfg[k]) for k in REQUIRED}
    for k in LISTS:
        items = [str(x) for x in cfg.get(k, [])]
        if is_agent:
            v[k] = ", ".join(items) if items else "nenhuma"
        else:
            v[k] = json.dumps([x.lower() if k == "IGNORED_NETWORKS" else x for x in items], ensure_ascii=False)
    logo = str(cfg.get("LOGO_URL", "")).strip()
    v["LOGO_IMG"] = (f'<img src="{logo}" alt="{cfg["ORG_NAME"]}" '
                     'style="height:48px;max-width:240px;margin-bottom:16px;border:0">') if logo else ""
    for ph, key in WF_IDS.items():
        v[ph] = str((cfg.get("WORKFLOW_IDS") or {}).get(key, "")).strip()
    for ph, key in CRED_IDS.items():
        v[ph] = str((cfg.get("CREDENTIAL_IDS") or {}).get(key, "")).strip()
    v["DATA_TABLE_ID"] = str(cfg.get("DATA_TABLE_ID", "")).strip()
    return v


EMPTY_OK = {"LOGO_IMG", "IGNORED_NETWORKS", "IGNORED_DESTINATIONS"}


def subst(s, v):
    def rep(m):
        k = m.group(1)
        if k in RESERVED or k not in v:
            return m.group(0)
        # valor vazio: mantém o marcador para aparecer na lista de pendências
        return v[k] if (v[k] != "" or k in EMPTY_OK) else m.group(0)
    return PLACEHOLDER.sub(rep, s)


def walk(o, v):
    if isinstance(o, dict):
        # credencial sem ID informado: mantém só o nome (o n8n pede para selecionar ao abrir o nó)
        if set(o.keys()) == {"id", "name"} and isinstance(o["id"], str):
            m = PLACEHOLDER.fullmatch(o["id"])
            if m and m.group(1).startswith("CRED_") and not v.get(m.group(1)):
                return {"name": o["name"]}
        out = {}
        for k, x in o.items():
            # resource locator vazio (ID de workflow/Data Table não informado): deixa para escolher na lista
            if isinstance(x, dict) and x.get("__rl") and isinstance(x.get("value"), str):
                m = PLACEHOLDER.fullmatch(x["value"])
                if m and m.group(1) in v and not v[m.group(1)]:
                    y = dict(x); y["mode"] = "list"; y["value"] = ""
                    out[k] = y
                    continue
            out[k] = walk(x, v)
        return out
    if isinstance(o, list):
        return [walk(x, v) for x in o]
    if isinstance(o, str):
        return subst(o, v)
    return o


def leftovers(obj):
    found = set()
    def rec(o, sticky=False):
        if isinstance(o, dict):
            st = sticky or o.get("type") == "n8n-nodes-base.stickyNote"
            for x in o.values():
                rec(x, st)
        elif isinstance(o, list):
            for x in o:
                rec(x, sticky)
        elif isinstance(o, str) and not sticky:
            found.update(m for m in PLACEHOLDER.findall(o) if m not in RESERVED)
    rec(obj)
    return found


def cmd_render(a):
    cfg = load_config(a.config)
    out = os.path.join(ROOT, a.out)
    if os.path.exists(out):
        shutil.rmtree(out)
    pend = {}
    for sub in ("workflows", "agent"):
        src_dir = os.path.join(ROOT, sub)
        os.makedirs(os.path.join(out, sub), exist_ok=True)
        for f in sorted(os.listdir(src_dir)):
            if not f.endswith(".json"):
                continue
            with open(os.path.join(src_dir, f), encoding="utf-8") as fh:
                data = json.load(fh)
            data = walk(data, values_for(cfg, sub == "agent"))
            left = leftovers(data)
            if left:
                pend[f"{sub}/{f}"] = sorted(left)
            with open(os.path.join(out, sub, f), "w", encoding="utf-8") as fh:
                json.dump(data, fh, ensure_ascii=False, indent=2)
            print(f"  ✔ {sub}/{f}")
    print(f"\nArquivos prontos em {a.out}/")
    if pend:
        print("\nAinda faltam (preencha no config.json ou selecione no n8n depois de importar):")
        for f, ks in pend.items():
            print(f"  - {f}: {', '.join(ks)}")
        print("\nIDs de workflow só existem depois de importar os sub-workflows: importe 01, 02, 04 e 03,\n"
              "copie os IDs da URL de cada um para WORKFLOW_IDS e rode o render de novo.")


# ------------------------------------------------------------------ check
SECRET_PATTERNS = [
    ("Chave de API Google (AIza...)", re.compile(r"AIza[0-9A-Za-z_\-]{30,}")),
    ("Token de webhook do Google Chat", re.compile(r"[?&]token=(?!__)[A-Za-z0-9_\-]{20,}")),
    ("Webhook do Google Chat com espaço real", re.compile(r"chat\.googleapis\.com/v1/spaces/(?!XXXX)[A-Za-z0-9_\-]{6,}")),
    ("Possível chave da API Meraki (40 hex)", re.compile(r"\b[0-9a-f]{40}\b")),
    ("URL de instância n8n cloud", re.compile(r"https://[a-z0-9\-]+\.app\.n8n\.cloud")),
    ("instanceId do n8n", re.compile(r'"instanceId"\s*:\s*"[0-9a-f]{20,}"')),
    ("ID de credencial do n8n", re.compile(r'"credentials"\s*:\s*\{[^{}]*\{\s*"id"\s*:\s*"(?!__)[A-Za-z0-9]{10,}"')),
    ("ID de planilha Google", re.compile(r"\b1[A-Za-z0-9_\-]{40,}\b")),
]
EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
EMAIL_OK = re.compile(r"@(exemplo\.com|example\.com|example\.org|users\.noreply\.github\.com)$", re.I)
SKIP_DIRS = {".git", "dist", "node_modules", "__pycache__"}


def iter_files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for f in files:
                if f.endswith((".json", ".md", ".py", ".yml", ".yaml", ".csv", ".txt", ".svg")) and f != "config.json":
                    yield os.path.join(root, f)


def cmd_check(a):
    paths = a.paths or [ROOT]
    problemas = 0
    for f in iter_files(paths):
        if os.path.abspath(f) == os.path.abspath(__file__):
            continue
        with open(f, encoding="utf-8", errors="ignore") as fh:
            txt = fh.read()
        for nome, pat in SECRET_PATTERNS:
            for m in pat.finditer(txt):
                linha = txt.count("\n", 0, m.start()) + 1
                print(f"✖ {os.path.relpath(f, ROOT)}:{linha}  {nome}: {m.group(0)[:60]}")
                problemas += 1
        for m in EMAIL.finditer(txt):
            if not EMAIL_OK.search(m.group(0)):
                linha = txt.count("\n", 0, m.start()) + 1
                print(f"✖ {os.path.relpath(f, ROOT)}:{linha}  E-mail real: {m.group(0)}")
                problemas += 1
    if problemas:
        print(f"\n{problemas} ocorrência(s). Troque por marcadores (__ASSIM__) ou valores de exemplo antes do commit.")
        sys.exit(1)
    print("✔ Nenhum segredo ou dado de organização encontrado.")


# ------------------------------------------------------------------ validate
def cmd_validate(a):
    base = os.path.join(ROOT, a.dir)
    node = shutil.which("node")
    erros = 0
    for f in iter_files([base]):
        if not f.endswith(".json"):
            continue
        with open(f, encoding="utf-8") as fh:
            try:
                data = json.load(fh)
            except json.JSONDecodeError as e:
                print(f"✖ {f}: JSON inválido ({e})"); erros += 1; continue
        for n in data.get("nodes", []):
            code = (n.get("parameters") or {}).get("jsCode")
            if not code or not node:
                continue
            with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tmp:
                tmp.write("(async function () {\n" + code + "\n});\n")
            r = subprocess.run([node, "--check", tmp.name], capture_output=True, text=True)
            os.unlink(tmp.name)
            if r.returncode:
                print(f"✖ {os.path.relpath(f, ROOT)} › {n['name']}\n{r.stderr.strip()[:400]}"); erros += 1
    if not node:
        print("(Node.js não encontrado: só o JSON foi validado)")
    print("✔ Validação concluída sem erros." if not erros else f"\n{erros} erro(s).")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("render"); r.add_argument("--config", default="config.json"); r.add_argument("--out", default="dist")
    c = sp.add_parser("check"); c.add_argument("paths", nargs="*")
    v = sp.add_parser("validate"); v.add_argument("--dir", default="dist")
    a = ap.parse_args()
    {"render": cmd_render, "check": cmd_check, "validate": cmd_validate}[a.cmd](a)
