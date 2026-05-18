Inicia a análise completa do dia.

## Passos

1. Verificar se `hoje/planilha.csv` existe. Se não existir, parar e avisar:
   > "Planilha não encontrada. Coloque o arquivo `planilha.csv` na pasta `hoje/` antes de continuar."

2. Verificar se a planilha contém as colunas: GRUPOS, CÓDIGO INTERNO, PRODUTO, PREÇO DE VENDA, ESTOQUE GERAL 2, UN 2, ESTOQUE DISPONÍVEL. Se faltar alguma, parar e avisar qual coluna está ausente.

3. Carregar a planilha na memória da sessão.

4. Salvar cópia da planilha em `historico/planilha_YYYY-MM-DD.csv` com a data de hoje.

5. Verificar se existe planilha de ontem em `historico/`. Se existir, comparar e exibir:
   - Produtos com preço alterado
   - Produtos que saíram do estoque
   - Produtos novos que entraram
   Se não existir planilha anterior, pular esta etapa sem avisar.

6. Listar todas as imagens presentes na pasta `hoje/` (jpg, jpeg, png, webp).

7. Para cada imagem, identificar a categoria do jornal lendo o conteúdo da imagem.

8. Analisar cada jornal seguindo as regras em `skills/regras-analise.md`, um por vez:
   - Exibir: "Analisando jornal [N] de [total] — Categoria: [categoria]"
   - Emitir as ações no padrão definido no CLAUDE.md
   - Guardar internamente as correções deste jornal (lista de strings, uma por ação)
   - Perguntar: "Confirma? Posso passar para o próximo jornal."
   - Aguardar confirmação antes de continuar

9. Após todos os jornais, verificar categorias faltando e emitir alertas conforme `skills/regras-analise.md`.

10. Gerar o arquivo `hoje/resultado.json` com todas as análises do dia no seguinte formato:
    ```json
    {
      "data": "YYYY-MM-DD",
      "jornais": [
        {
          "categoria": "Nome da categoria",
          "imagem": "hoje/nome_exato_do_arquivo.jpg",
          "correcoes": ["Ação 1", "Ação 2"]
        }
      ]
    }
    ```
    - Usar o caminho relativo exato da imagem como aparece na pasta `hoje/`
    - Se o jornal não tiver nenhuma ação, deixar `"correcoes": []`
    - Usar a data de hoje no campo `"data"`

11. Executar o script Python para gerar o documento Word usando o Bash tool:
    ```
    "C:\Users\luish\AppData\Local\Programs\Python\Python311\python.exe" ".claude/hooks/gerar_word.py"
    ```
    - Exibir o caminho do arquivo gerado para o usuário
    - O arquivo será salvo em `hoje/Jornais_YYYY-MM-DD.docx`
