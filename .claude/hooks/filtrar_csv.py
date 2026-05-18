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
with open(planilha, encoding="latin-1") as f:
    lines = f.readlines()

# Linha 0: título, linha 1: filtros, linha 2: cabeçalho real
reader = csv.DictReader(lines[2:], delimiter=";")
for row in reader:
    grupos = (row.get("Grupo") or "").upper().strip()
    if termo in grupos:
        rows.append(row)

if not rows:
    print(f"Nenhum produto encontrado para '{termo}'.")
    sys.exit(0)

print(f"{len(rows)} produtos | GRUPO contendo '{termo}':\n")
for row in rows:
    codigo = (row.get("Código Interno") or "").strip()
    produto = (row.get("Produto") or "").strip()
    preco = (row.get("Preço de Venda") or "").strip()
    est = (row.get("Estoque Geral 2") or "").strip()
    unid = (row.get("Un. 2") or "").strip()
    disp = (row.get("Estoque Disponível") or "").strip()
    print(f"{codigo} | {produto} | R$ {preco} | Est:{est} {unid} | Disp:{disp}")
