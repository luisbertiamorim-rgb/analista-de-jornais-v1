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

# Produtos que usam Estoque_Disponivel em vez de Estoque_Geral (regra de excecao)
EXCECOES_ESTOQUE_DISPONIVEL = {
    "AZEITONA", "COGUMELO", "CATCHUP", "MOSTARDA", "MAIONESE",
    "TOMATE SECO", "PIMENTA BIQUINHO", "MOLHO", "CALDO DE GALINHA"
}

if not os.path.exists(planilha):
    print(f"Erro: {planilha} nao encontrada")
    sys.exit(1)

rows = []
modo = "grupo"
with open(planilha, encoding="latin-1") as f:
    lines = f.readlines()
for row in csv.DictReader(lines[2:], delimiter=";"):
    grupos = (row.get("Grupo") or "").upper().strip()
    if termo in grupos:
        rows.append(row)

if not rows:
    modo = "produto"
    for row in csv.DictReader(lines[2:], delimiter=";"):
        produto = (row.get("Produto") or "").upper().strip()
        if termo in produto:
            rows.append(row)

if not rows:
    print(f"Nenhum produto encontrado para '{termo}'.")
    sys.exit(0)

def status_estoque(row):
    produto = (row.get("Produto") or "").upper()
    est_geral = (row.get("Estoque Geral 2") or "0").strip()
    est_disp = (row.get("Estoque Dispon\xedvel") or "0").strip()
    eh_excecao = any(exc in produto for exc in EXCECOES_ESTOQUE_DISPONIVEL)
    try:
        geral = float(est_geral.replace(".", "").replace(",", "."))
    except ValueError:
        geral = 0.0
    try:
        disp = float(est_disp.replace(".", "").replace(",", "."))
    except ValueError:
        disp = 0.0
    if eh_excecao:
        return (disp > 0), (f"Disp:{est_disp} kg" if disp > 0 else "SEM ESTOQUE")
    return (geral > 0), (f"Est:{est_geral}" if geral > 0 else "SEM ESTOQUE")

disponiveis = []
sem_estoque = []
for row in rows:
    tem, marcador = status_estoque(row)
    (disponiveis if tem else sem_estoque).append((row, marcador))

print(f"{len(rows)} produtos | {'GRUPO' if modo == 'grupo' else 'PRODUTO'} contendo '{termo}' | {len(disponiveis)} disponiveis, {len(sem_estoque)} sem estoque:\n")

for row, marcador in disponiveis:
    codigo = (row.get("C\xf3digo Interno") or "").strip()
    produto = (row.get("Produto") or "").strip()
    preco = (row.get("Pre\xe7o de Venda") or "").strip()
    unid = (row.get("Un. 2") or "").strip()
    print(f"{codigo} | {produto} | R$ {preco} | {unid} | {marcador}")

if sem_estoque:
    print(f"\n--- SEM ESTOQUE ({len(sem_estoque)}) ---")
    for row, marcador in sem_estoque:
        codigo = (row.get("C\xf3digo Interno") or "").strip()
        produto = (row.get("Produto") or "").strip()
        preco = (row.get("Pre\xe7o de Venda") or "").strip()
        print(f"{codigo} | {produto} | R$ {preco} | {marcador}")
