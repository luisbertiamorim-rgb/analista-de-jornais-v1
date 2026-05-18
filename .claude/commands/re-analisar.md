Re-analisa um jornal específico após uma correção manual.

## Uso

```
/re-analisar [nome do arquivo ou categoria]
```

Exemplo: `/re-analisar frango` ou `/re-analisar jornal3.jpg`

## Passos

1. Identificar qual jornal deve ser re-analisado pelo argumento fornecido.
   - Se for nome de arquivo: localizar diretamente em `hoje/`
   - Se for categoria: localizar a imagem que pertence a essa categoria

2. Identificar a categoria do jornal lendo a imagem. Carregar apenas os produtos da categoria executando:
   ```
   python ".claude/hooks/filtrar_csv.py" "[categoria]"
   ```

3. Analisar o jornal do zero, aplicando todas as regras de `skills/regras-analise.md`.

4. Exibir as ações no padrão definido no CLAUDE.md.

5. Informar: "Re-análise concluída para [categoria/arquivo]."
