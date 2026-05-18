Inicia a análise completa do dia.

## Passos

1. Verificar se `hoje/planilha.csv` existe. Se não existir, parar e avisar:
   > "Planilha não encontrada. Coloque o arquivo `planilha.csv` na pasta `hoje/` antes de continuar."

2. Ler apenas a terceira linha de `hoje/planilha.csv` (offset=2, limit=1) para validar se as colunas obrigatórias estão presentes: Grupo, Código Interno, Produto, Preço de Venda, Estoque Geral 2, Un. 2, Estoque Disponível. Se faltar alguma, parar e avisar qual coluna está ausente.
   - O hook `salvar_historico.py` executará automaticamente neste momento: salvará cópia em `historico/` e exibirá a comparação com o dia anterior.

3. Listar todas as imagens presentes na pasta `hoje/` (jpg, jpeg, png, webp).

4. Para cada imagem, executar em sequência (uma por vez):
   a. Ler a imagem e identificar a categoria do jornal pelo conteúdo visual
   b. Carregar apenas os produtos da categoria executando:
      ```
      python ".claude/hooks/filtrar_csv.py" "[categoria identificada]"
      ```
   c. Exibir: "Analisando jornal [N] de [total] — Categoria: [categoria]"
   d. Analisar o jornal contra os produtos retornados, seguindo `skills/regras-analise.md`
   e. Emitir as ações no padrão definido no CLAUDE.md
   f. Guardar internamente as correções deste jornal (lista de strings, uma por ação)
   g. Perguntar: "Confirma? Posso passar para o próximo jornal."
   h. Aguardar confirmação antes de continuar

5. Após todos os jornais, verificar categorias faltando e emitir alertas conforme `skills/regras-analise.md`.

6. Gerar o arquivo `hoje/resultado.json` com todas as análises do dia:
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

7. Executar o script para gerar o documento Word:
   ```
   python ".claude/hooks/gerar_word.py"
   ```
   Exibir o caminho do arquivo gerado (`hoje/Jornais_YYYY-MM-DD.docx`).
