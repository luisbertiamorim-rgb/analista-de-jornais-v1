import json
import sys
import os
import csv
import glob

# Garante que caminhos relativos funcionem a partir da raiz do projeto
_project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(_project_dir)

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)

# Só executar quando Claude tenta ler um CSV da pasta hoje/
tool_input = data.get("tool_input", {})
file_path = str(tool_input.get("file_path", ""))

eh_csv_de_hoje = file_path.endswith(".csv") and "hoje" in file_path.replace("\\", "/")
if not eh_csv_de_hoje:
    sys.exit(0)

# Verificar se o arquivo existe
if not os.path.exists(file_path):
    print(json.dumps({
        "decision": "block",
        "reason": f"Arquivo não encontrado: {file_path}. Coloque o CSV na pasta hoje/ antes de continuar."
    }))
    sys.exit(0)

# Verificar colunas obrigatórias (compara sem maiúsculas/minúsculas)
colunas_obrigatorias = [
    "grupo", "código interno", "produto",
    "preço de venda", "estoque geral 2", "un. 2", "estoque disponível"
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
