#!/usr/bin/env python3
"""
Filtra hoje/planilha.csv por categoria e exibe resultado compacto.
Uso: python ".claude/hooks/filtrar_csv.py" <termo_busca>
"""
import csv
import sys
import os

_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(_project_dir)

if len(sys.argv) < 2:
    print("Uso: python filtrar_csv.py <categoria>")
    sys.exit(1)

termo = sys.argv[1].upper().strip()
planilha = "hoje/planilha.csv"

if not os.path.exists(planilha):
    print(f"Erro: {planilha} não encontrada")
    sys.exit(1)

rows = []
modo = "grupo"
with open(planilha, encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    for row in reader:
        grupos = (row.get("Grupo") or "").upper().strip()
        if termo in grupos:
            rows.append(row)

# fallback: busca por nome do produto quando nenhum grupo bate
if not rows:
    modo = "produto"
    with open(planilha, encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            produto = (row.get("Produto") or "").upper().strip()
            if termo in produto:
                rows.append(row)

if not rows:
    print(f"Nenhum produto encontrado para '{termo}'.")
    sys.exit(0)

print(f"{len(rows)} produtos | {'GRUPO' if modo == 'grupo' else 'PRODUTO'} contendo '{termo}':\n")
for row in rows:
    codigo = (row.get("Codigo_Interno") or "").strip()
    produto = (row.get("Produto") or "").strip()
    preco = (row.get("Preco_de_Venda") or "").strip()
    est = (row.get("Estoque_Geral") or "").strip()
    unid = (row.get("Un") or "").strip()
    disp = (row.get("Estoque_Disponivel") or "").strip()
    print(f"{codigo} | {produto} | R$ {preco} | Est:{est} {unid} | Disp:{disp}")
