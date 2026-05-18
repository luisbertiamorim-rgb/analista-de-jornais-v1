import json
import sys
import os
import shutil
import csv
from datetime import date, timedelta

# Garante que caminhos relativos funcionem a partir da raiz do projeto
_project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(_project_dir)

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)

# Só executar quando Claude lê um CSV da pasta hoje/
tool_input = data.get("tool_input", {})
file_path = str(tool_input.get("file_path", ""))

eh_csv_de_hoje = file_path.endswith(".csv") and "hoje" in file_path.replace("\\", "/")
if not eh_csv_de_hoje:
    sys.exit(0)

if not os.path.exists(file_path):
    sys.exit(0)

# Salvar cópia no histórico com a data de hoje
hoje_str = date.today().strftime("%Y-%m-%d")
nome_arquivo = os.path.basename(file_path)
destino = os.path.join("historico", f"{hoje_str}_{nome_arquivo}")

os.makedirs("historico", exist_ok=True)

if not os.path.exists(destino):
    shutil.copy2(file_path, destino)

# Comparar com o CSV de ontem (qualquer arquivo do dia anterior)
ontem_str = (date.today() - timedelta(days=1)).strftime("%Y-%m-%d")
arquivos_ontem = [
    f for f in os.listdir("historico")
    if f.startswith(ontem_str) and f.endswith(".csv")
]

if not arquivos_ontem:
    sys.exit(0)

planilha_ontem = os.path.join("historico", arquivos_ontem[0])

def carregar_planilha(path):
    produtos = {}
    try:
        with open(path, encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                # Aceita tanto maiúsculas quanto minúsculas
                codigo = (row.get("Código Interno") or row.get("CÓDIGO INTERNO") or "").strip()
                if codigo:
                    produtos[codigo] = {
                        "nome": (row.get("Produto") or row.get("PRODUTO") or "").strip(),
                        "preco": (row.get("Preço de Venda") or row.get("PREÇO DE VENDA") or "").strip(),
                    }
    except Exception:
        pass
    return produtos

hoje_dados = carregar_planilha(file_path)
ontem_dados = carregar_planilha(planilha_ontem)

alteracoes_preco = []
saiu_estoque = []
produtos_novos = []

for codigo, dado in hoje_dados.items():
    if codigo not in ontem_dados:
        produtos_novos.append(f"  + {dado['nome']} ({codigo}) — R$ {dado['preco']}")
    elif dado["preco"] != ontem_dados[codigo]["preco"]:
        alteracoes_preco.append(
            f"  ~ {dado['nome']} ({codigo}): R$ {ontem_dados[codigo]['preco']} → R$ {dado['preco']}"
        )

for codigo, dado in ontem_dados.items():
    if codigo not in hoje_dados:
        saiu_estoque.append(f"  - {dado['nome']} ({codigo})")

linhas = ["\n--- Comparação com planilha de ontem ---"]
if alteracoes_preco:
    linhas.append(f"Preços alterados ({len(alteracoes_preco)}):")
    linhas.extend(alteracoes_preco)
if saiu_estoque:
    linhas.append(f"Saíram do estoque ({len(saiu_estoque)}):")
    linhas.extend(saiu_estoque)
if produtos_novos:
    linhas.append(f"Produtos novos ({len(produtos_novos)}):")
    linhas.extend(produtos_novos)
if not (alteracoes_preco or saiu_estoque or produtos_novos):
    linhas.append("Nenhuma alteração em relação a ontem.")

linhas.append("----------------------------------------\n")

print("\n".join(linhas))
sys.exit(0)
