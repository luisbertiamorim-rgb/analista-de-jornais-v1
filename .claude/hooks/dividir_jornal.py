"""
Divide imagens de jornais densos em secoes menores para leitura precisa.
Uso: python dividir_jornal.py <caminho_da_imagem>
Gera: hoje/secoes/<nome>_S1.jpg ate _S4.jpg
"""
import sys
import os
from PIL import Image

def dividir(caminho_imagem):
    img = Image.open(caminho_imagem)
    largura, altura = img.size

    nome_base = os.path.splitext(os.path.basename(caminho_imagem))[0]
    pasta_saida = os.path.join("hoje", "secoes")
    os.makedirs(pasta_saida, exist_ok=True)

    # Remove cabecalho (logo/titulo) e rodape (validade)
    topo = int(altura * 0.18)
    fundo = int(altura * 0.95)
    area_produtos = img.crop((0, topo, largura, fundo))
    ap_largura, ap_altura = area_produtos.size

    # Divide em 2 colunas x 2 linhas = 4 secoes
    meio_x = ap_largura // 2
    meio_y = ap_altura // 2
    sobreposicao = 30  # pixels extras em cada borda para nao cortar texto

    secoes = {
        "S1": (0,             0,             meio_x + sobreposicao, meio_y + sobreposicao),
        "S2": (meio_x - sobreposicao, 0,    ap_largura,            meio_y + sobreposicao),
        "S3": (0,             meio_y - sobreposicao, meio_x + sobreposicao, ap_altura),
        "S4": (meio_x - sobreposicao, meio_y - sobreposicao, ap_largura, ap_altura),
    }

    arquivos_gerados = []
    for nome_secao, coords in secoes.items():
        secao = area_produtos.crop(coords)
        caminho_saida = os.path.join(pasta_saida, f"{nome_base}_{nome_secao}.jpg")
        secao.save(caminho_saida, "JPEG", quality=92)
        arquivos_gerados.append(caminho_saida)

    print(f"Dividido em {len(arquivos_gerados)} secoes:")
    for f in arquivos_gerados:
        print(f"  {f}")

    return arquivos_gerados

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python dividir_jornal.py <caminho_da_imagem>")
        sys.exit(1)
    dividir(sys.argv[1])
