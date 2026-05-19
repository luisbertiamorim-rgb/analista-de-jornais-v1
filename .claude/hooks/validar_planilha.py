import json
import sys
import os
import csv

_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(_project_dir)

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)

tool_input = data.get("tool_input", {})
file_path = str(tool_input.get("file_path", ""))

eh_csv_de_hoje = file_path.endswith(".csv") and "hoje" in file_path.replace("\\", "/")
if not eh_csv_de_hoje:
    sys.exit(0)

if not os.path.exists(file_path):
    print(json.dumps({
        "decision": "block",
        "reason": f"Arquivo não encontrado: {file_path}. Coloque o CSV na pasta hoje/ antes de continuar."
    }))
    sys.exit(0)

colunas_obrigatorias = [
    "grupo", "codigo_interno", "produto",
    "preco_de_venda", "estoque_geral", "un", "estoque_disponivel"
]

try:
    with open(file_path, encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        colunas_presentes = [c.lower() for c in (reader.fieldnames or [])]
except Exception as e:
    print(json.dumps({
        "decision": "block",
        "reason": f"Erro ao ler o CSV: {str(e)}"
    }))
    sys.exit(0)

faltando = [c for c in colunas_obrigatorias if c not in colunas_presentes]
if faltando:
    print(json.dumps({
        "decision": "block",
        "reason": f"Colunas ausentes no CSV: {', '.join(faltando)}. Verifique o arquivo."
    }))
    sys.exit(0)

sys.exit(0)
