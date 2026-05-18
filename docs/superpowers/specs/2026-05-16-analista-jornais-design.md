# Design: Analista de Jornais
**Data:** 2026-05-16  
**Status:** Aprovado

---

## Visão Geral

Sistema de análise de jornais promocionais de varejo para mercadorias perecíveis e não perecíveis. A cada dia, o usuário fornece uma planilha CSV atualizada e até 22 imagens de jornais. Claude analisa cada jornal individualmente, compara com a planilha e emite comandos de correção em texto para a equipe de marketing.

**Saída:** texto puro (4 formatos de ação) — sem edição de imagens.  
**Precisão:** um jornal por vez, sequencial.  
**Volume:** ~22 jornais/dia.

---

## Estrutura de Pastas

```
📁 Analista de Jornais/
   ├── 📁 hoje/
   │    ├── planilha.csv           ← planilha do dia (atualizada diariamente)
   │    ├── jornal1.jpg
   │    └── jornal2.jpg ...        ← até 22 jornais (nomes arbitrários)
   ├── 📁 historico/
   │    └── planilha_2026-05-15.csv  ← salvo automaticamente via hook
   └── 📁 .claude/
        ├── CLAUDE.md
        └── skills/
             ├── regras-analise.md
             └── formatacao.md
```

---

## Arquivos e Responsabilidades

| Arquivo | Tipo | Quando é lido | Responsabilidade |
|---|---|---|---|
| `CLAUDE.md` | Regras do projeto | Sempre, toda conversa | Identidade, fluxo de trabalho, restrições globais |
| `skills/regras-analise.md` | SKILL.md (automático) | Quando Claude julga relevante | Todas as regras de negócio |
| `skills/formatacao.md` | SKILL.md (automático) | Quando Claude julga relevante | Tabela de abreviações e formatação de nomes |
| `/analisar-dia` | Slash command | Quando usuário digita | Inicia análise do dia completo |
| `/re-analisar` | Slash command | Quando usuário digita | Re-analisa jornal específico após correção |

---

## Fluxo de Trabalho do Dia

```
1. Usuário coloca planilha.csv e jornais na pasta /hoje/
2. Usuário digita: /analisar-dia
3. Hook PreToolUse valida: planilha.csv existe? Tem as colunas esperadas?
4. Claude lê planilha.csv → mantém em memória durante toda a sessão
5. Hook PostToolUse salva cópia em /historico/planilha_YYYY-MM-DD.csv
6. Hook compara planilha de hoje com a de ontem → exibe alerta de mudanças
7. Claude lista imagens disponíveis na pasta /hoje/
8. Claude identifica categoria de cada jornal lendo o conteúdo da imagem
9. Para cada jornal (um por vez):
     a. Analisa produtos visíveis
     b. Compara com planilha (preço, estoque, similares)
     c. Emite comandos no padrão definido
     d. Aguarda confirmação antes do próximo
10. Ao final: alerta se alguma categoria esperada não apareceu
```

---

## As 4 Ações e Padrões de Texto

Saída sempre neste formato exato, para envio via WhatsApp:

```
Retirar: [Nome do produto na imagem], [código].

Corrigir preço: [Nome do produto na imagem], [código] para R$ X,XX.

Trocar: [Nome do produto na imagem], [código na imagem], [R$ X,XX na imagem],
        por [Nome formatado da planilha], [Código Interno], R$ X,XX.

Colocar: [Nome formatado da planilha], [Código Interno], R$ X,XX.
```

---

## Regras de Negócio

### Regras de Ação

| Situação | Ação |
|---|---|
| Produto no jornal com preço diferente da planilha | Corrigir preço |
| Produto no jornal não existe na planilha | Retirar |
| Produto existe na planilha, mas há similar mais barato | Trocar |
| Produto não existe na planilha, mas há similar disponível | Trocar |
| Jornal com menos itens do que o mínimo | Colocar |

### Definição de Produto Similar

Similar = mesmo produto, marcas diferentes.  
Exemplo: Contra Filé Frijob ↔ Contra Filé Beef Club → são similares.

**Não são similares:** cortes diferentes do mesmo produto.  
Exemplo: Frango Inteiro ≠ Frango em Cubos ≠ Frango Filé — cada denominação é produto distinto.  
Exceção: se o próprio jornal já especifica "em cubos", "fatiado", "picado" — aí compara com o mesmo corte na planilha.

### Exceções à Ação Trocar (nunca trocar)

As categorias abaixo devem ter todos os seus produtos presentes na planilha incluídos no jornal — não substituir por similar:

- Vegetais (cenoura, couve-flor, batata, alho, etc.)
- Linguiça Calabresa
- Linguiça Toscana
- Óleos
- Queijo Muçarela
- Manteiga e derivados

### Regra de Quantidade

- Jornais de **Frango** e **Suíno**: sempre exatamente **12 itens**.
- Demais categorias: sem quantidade mínima definida (preencher conforme estoque).

### Regra de Duplicatas

Nenhum jornal pode conter dois produtos similares.  
Exemplo proibido: Meio da Asa Pioneiro + Meio da Asa Seara no mesmo jornal.

### Regra de Categoria

Cada jornal é de uma única categoria. Nunca misturar categorias.  
Exemplos: frango não entra no jornal de carne; suíno não entra no jornal de frango.

Claude identifica a categoria do jornal lendo o conteúdo da imagem — não pelo nome do arquivo.

### Regra BOA CARNE

Produtos da marca BOA CARNE têm dois jornais próprios, exclusivos:
- Jornal 1: produtos com classificação **PRECOCE**
- Jornal 2: produtos **sem** classificação PRECOCE

Demais marcas (Frijob, Frigoraça, Ramax, Frigol, etc.) podem aparecer juntas no mesmo jornal.

### Regra de Nobreza (prioridade para ação Colocar)

**Priorizar** cortes mais atrativos:
- Carne: Contra Filé, Coxão Mole, Coxão Duro, Alcatra, Patinho
- Frango: Coxa Pilão, Meio da Asa, Peito

**Evitar** itens de baixo apelo visual:
- Carne: CMS (Carne Mecanicamente Separada), Sangria
- Frango: Dorso, Fígado, Pescoço

### Regra de Estoque

- Verificar disponibilidade pelo campo **ESTOQUE GERAL 2** (em caixas).
- **Exceção:** os produtos abaixo têm ESTOQUE GERAL 2 zerado por padrão — verificar pelo **ESTOQUE DISPONÍVEL** (em kg):
  - Azeitonas, Cogumelos, Catchup, Mostarda, Maionese, Tomate Seco, Pimenta Biquinho, Molhos, Caldo de Galinha.

### Regra de Miúdos

Produtos classificados como MIÚDOS pertencem a um jornal próprio e exclusivo — não entram em outros jornais.

---

## Formatação de Nomes

Ao exibir qualquer nome de produto vindo da planilha, aplicar as substituições abaixo:

| Original na planilha | Exibir como |
|---|---|
| Prefixo de categoria (SUINO, FRANGO, CARNE, VEGETAL...) | Remover |
| Código numérico no final `(108)` | Remover |
| `S/OSSO` | `SEM OSSO` |
| `C/OSSO` | `COM OSSO` |
| `S/PELE` | `SEM PELE` |
| `C/PELE` | `COM PELE` |
| `S/COURO` | `SEM COURO` |
| `INDIV` | `INDIVIDUAL` |
| `CONG` | `CONGELADO` |

**Exemplo completo:**
> Planilha: `SUINO COPA LOMBO S/OSSO (SOBREPALETA) ECOFRIGO (108)`  
> Exibir: `COPA LOMBO SEM OSSO (SOBREPALETA) ECOFRIGO`

---

## Hooks

### PreToolUse — Validação da planilha

Antes de iniciar qualquer análise, verificar:
- `hoje/planilha.csv` existe?
- Possui as colunas: GRUPOS, CÓDIGO INTERNO, PRODUTO, PREÇO DE VENDA, ESTOQUE GERAL 2, UN 2, ESTOQUE DISPONÍVEL?

Se falhar: interromper e avisar o usuário antes de continuar.

### PostToolUse — Salvar histórico e comparar

Após carregar a planilha do dia:
1. Salvar cópia em `historico/planilha_YYYY-MM-DD.csv`
2. Carregar planilha do dia anterior do histórico
3. Comparar e exibir:
   - Produtos que saíram (estoque zerado ou removidos)
   - Produtos com preço alterado
   - Produtos novos que entraram

---

## Funcionalidades Aprovadas

### Alerta de categoria faltando

Ao final da sessão, se uma categoria esperada (ex: Frango, Suíno, Carne) não aparecer em nenhum dos jornais analisados, Claude emite um alerta. Pode indicar jornal esquecido ou categoria sem estoque no dia.

### Comparação com dia anterior

Antes da análise, Claude compara a planilha de hoje com a de ontem e lista:
- O que mudou de preço
- O que saiu do estoque
- O que entrou como novo produto

Isso dá ao usuário contexto antes de começar as correções.

---

## Decisões de Arquitetura

| Decisão | Escolha | Motivo |
|---|---|---|
| Agentes | Único agente principal | Precisão > velocidade; contexto unificado garante consistência |
| Subagentes | Nenhum | Sem ganho real; adicionaria complexidade sem benefício |
| Processamento | Um jornal por vez | Evita confusão entre categorias e garante análise completa |
| Saída | Texto puro | Claude não edita imagens; equipe de marketing aplica as correções |
| Identificação de categoria | Leitura da imagem | Arquivos têm nomes arbitrários, não informativos |

---

## O que foi descartado

| Ideia original | Decisão | Motivo |
|---|---|---|
| "Imagem corrigida" como saída | Descartado | Claude não edita imagens |
| Subagentes por categoria | Descartado | Complexidade sem ganho de precisão |
| Processar todos os jornais de uma vez | Descartado | Risco de análise superficial; um por vez garante qualidade |
