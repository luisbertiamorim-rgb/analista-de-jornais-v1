# Regras de Formatação de Nomes de Produtos

Sempre que exibir um nome de produto vindo da planilha, aplicar todas as regras abaixo antes de mostrar ao usuário.

## Tabela de substituições

| O que aparece na planilha | Substituir por | Tipo |
|---|---|---|
| `SUINO` (no início) | Remover | Prefixo de categoria |
| `FRANGO` (no início) | Remover | Prefixo de categoria |
| `CARNE` (no início) | Remover | Prefixo de categoria |
| `VEGETAL` (no início) | Remover | Prefixo de categoria |
| `OLEO` (no início) | Remover | Prefixo de categoria |
| `MIUDO` (no início) | Remover | Prefixo de categoria |
| `VG/` (no início) | Remover | Prefixo de categoria |
| `BOV` (no início) | Remover | Prefixo de categoria |
| `(108)` ou qualquer `(número)` no final | Remover | Código de controle |
| `S/OSSO` | `SEM OSSO` | Abreviação |
| `C/OSSO` | `COM OSSO` | Abreviação |
| `S/PELE` | `SEM PELE` | Abreviação |
| `C/PELE` | `COM PELE` | Abreviação |
| `S/COURO` | `SEM COURO` | Abreviação |
| `INDIV` | `INDIVIDUAL` | Abreviação |
| `CONG` | `CONGELADO` | Abreviação |

## Exemplo completo

**Antes (planilha):**
```
SUINO COPA LOMBO S/OSSO (SOBREPALETA) ECOFRIGO (108)
```

**Depois (exibir):**
```
COPA LOMBO SEM OSSO (SOBREPALETA) ECOFRIGO
```

## Ordem de aplicação

1. Remover prefixo de categoria do início
2. Expandir abreviações (`S/OSSO` → `SEM OSSO`, etc.)
3. Remover código numérico do final `(número)`

## Importante

- Aplicar em **todo** nome de produto exibido nas ações Trocar e Colocar
- Não aplicar ao nome que aparece na imagem do jornal — esse deve ser transcrito exatamente como está
- O código interno (número separado) continua sendo exibido como campo próprio, nunca embutido no nome

