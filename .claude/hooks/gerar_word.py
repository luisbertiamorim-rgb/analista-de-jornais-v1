import json
import sys
import os
from datetime import date
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

_project_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(_project_dir)

resultado_path = os.path.join("hoje", "resultado.json")
if not os.path.exists(resultado_path):
    print("Erro: arquivo hoje/resultado.json nao encontrado.")
    sys.exit(1)

with open(resultado_path, encoding="utf-8-sig") as f:
    dados = json.load(f)

doc = Document()

section = doc.sections[0]
section.top_margin = Inches(1)
section.bottom_margin = Inches(1)
section.left_margin = Inches(1.2)
section.right_margin = Inches(1.2)

data_str = dados.get("data", date.today().strftime("%Y-%m-%d"))
jornais = dados.get("jornais", [])

for i, jornal in enumerate(jornais):
    categoria = jornal.get("categoria", "")
    correcoes = jornal.get("correcoes", [])
    imagem = jornal.get("imagem", "")

    if i > 0:
        doc.add_page_break()

    tem_correcoes = len(correcoes) > 0

    if tem_correcoes:
        titulo = f"JORNAL {categoria.upper()} CORRIGIDO"
    else:
        titulo = f"JORNAL {categoria.upper()}"

    p = doc.add_paragraph()
    run = p.add_run(titulo)
    run.bold = True
    run.font.size = Pt(16)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(10)

    if imagem and os.path.exists(imagem):
        doc.add_picture(imagem, width=Inches(5.5))
        doc.add_paragraph().paragraph_format.space_after = Pt(8)

    if tem_correcoes:
        for correcao in correcoes:
            p = doc.add_paragraph(correcao)
            p.paragraph_format.space_after = Pt(4)
    else:
        p = doc.add_paragraph("Jornal sem alterações")

nome_arquivo = f"Jornais_{data_str}.docx"
caminho_saida = os.path.join("hoje", nome_arquivo)
doc.save(caminho_saida)
print(f"Documento Word gerado: hoje/{nome_arquivo}")
