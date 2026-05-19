# Regras de Análise de Jornais

## As 4 ações e quando aplicar

| Situação | Ação |
|---|---|
| Produto no jornal com preço diferente da planilha | Corrigir preço |
| Produto no jornal não existe na planilha | Retirar |
| Produto existe na planilha, mas há similar mais barato disponível | Trocar |
| Produto não existe na planilha, mas há similar disponível | Trocar |
| Jornal com menos itens do que o mínimo exigido | Colocar |

---

## Definição de produto similar

Similar = mesmo produto, marcas diferentes.  
Exemplo: Contra Filé Frijob ↔ Contra Filé Beef Club → similares.

**Cortes específicos NÃO são similares ao produto inteiro:**
- Frango Inteiro ≠ Frango em Cubos ≠ Frango Filé ≠ Frango Picado
- Cada denominação (picado, fatiado, em cubos, filé) é produto distinto
- Exceção: se o jornal já especifica o corte, comparar apenas com o mesmo corte na planilha

---

## Exceções à ação Trocar

As categorias abaixo **nunca** recebem ação Trocar. Todos os produtos dessas categorias que estiverem na planilha com estoque devem constar no jornal:

- Vegetais (cenoura, couve-flor, batata, alho, cebola, etc.)
- Linguiça Calabresa
- Linguiça Toscana
- Salsicha
- Óleos
- Queijo Muçarela
- Manteiga e derivados
- Peixes (tilápia, sardinha, pangasius, merluza, etc.)

---

## Regra de quantidade mínima

- Jornais de **Frango**: exatamente **12 itens**
- Jornais de **Suíno**: exatamente **12 itens**
- **Demais categorias**: todo produto da planilha com estoque deve constar no jornal — gerar Colocar para qualquer ausente

---

## Regra de jornal de Queijo Muçarela

**Produtos permitidos neste jornal:**
- Queijo Muçarela (todas as marcas com estoque — gerar Colocar para qualquer ausente)
- Queijo Coalho somente na forma **peça** (ex: "PECA", "PÇS") — gerar Colocar para peças ausentes com estoque

**Produtos que NÃO entram neste jornal (não gerar Colocar):**
- Queijo Coalho Espeto
- Queijo Coalho Temperado (TEMP.)
- Queijo Coalho em outros formatos (ex: 12x0,340)
- Queijo Muçarela Saco
- Queijo Prato, Queijo Minas, Parmesão e demais tipos

---

## Regra de jornal de Frios (Presunto / Apresuntado / Mortadela / Bacon)

**Presunto, Apresuntado e Mortadela:** todos os produtos da planilha com estoque devem constar no jornal — gerar Colocar para qualquer ausente.

**Bacon — ordem de prioridade:**

1. **Prioridade 1 — Manta, Pernil e Paleta:** devem estar presentes no jornal. Gerar Colocar para qualquer um ausente na planilha com estoque.
2. **Prioridade 2 — Cubos e Fatiado:**
   - Se já estiverem no jornal: aplicar apenas Trocar se houver similar mais barato na planilha.
   - Se não estiverem no jornal: gerar Colocar para ao menos 2 produtos dessas subcategorias.

---

## Regra de duplicatas

Nenhum jornal pode conter dois produtos similares.  
Exemplo proibido: Meio da Asa Pioneiro + Meio da Asa Seara no mesmo jornal.  
Nesse caso, manter o mais barato e aplicar Retirar no outro.

---

## Regra de categoria

- Cada jornal pertence a uma única categoria
- Nunca misturar categorias (frango não entra no jornal de carne; suíno não entra no jornal de frango)
- Identificar a categoria lendo o conteúdo da imagem — nunca pelo nome do arquivo

---

## Regra de jornal de marca exclusiva

**Identificação:** Ao ler a imagem do jornal, verificar se todos os produtos pertencem a uma única marca. Se sim, classificar imediatamente como jornal de marca exclusiva antes de iniciar a análise.

Se todos os produtos visíveis no jornal pertencem a uma única marca, o jornal é exclusivo dessa marca:
- Ação **Colocar**: sugerir apenas produtos dessa mesma marca que estejam na planilha com estoque — nunca sugerir produtos de outras marcas
- Ação **Trocar**: nunca trocar por produto de outra marca
- Se a marca tiver menos produtos disponíveis do que o mínimo exigido, registrar como observação — a restrição de marca se sobrepõe ao mínimo de itens

**Exceção fixa — jornal Valle Del Plata:** O Tomate Seco em Conserva Cheff D'Casa sempre acompanha os produtos Valle Del Plata. A presença desse produto não descaracteriza o jornal como exclusivo Valle Del Plata.

---

## Regra BOA CARNE

Produtos da marca BOA CARNE têm jornais próprios e exclusivos:
- **Jornal PRECOCE**: apenas produtos BOA CARNE com classificação PRECOCE
- **Jornal BOA CARNE**: apenas produtos BOA CARNE sem classificação PRECOCE

Demais marcas (Frijob, Frigoraça, Ramax, Frigol, etc.) podem aparecer juntas no mesmo jornal.

---

## Regra de nobreza — prioridade para ação Colocar

Ao sugerir produtos para preencher um jornal, priorizar cortes mais atrativos:

**Priorizar (cortes nobres):**
- Carne bovina: Contra Filé, Coxão Mole, Coxão Duro, Alcatra, Patinho, Picanha
- Frango: Coxa Pilão, Meio da Asa, Peito, Sobrecoxa

**Evitar (baixo apelo visual):**
- Carne bovina: CMS (Carne Mecanicamente Separada), Sangria, Mocotó
- Frango: Dorso, Fígado, Pescoço, Pé, Miúdos

---

## Regra de estoque

- Verificar disponibilidade pelo campo **ESTOQUE GERAL 2** (em caixas)
- Produto com ESTOQUE GERAL 2 = 0 não deve ser colocado no jornal

**Exceção — verificar pelo ESTOQUE DISPONÍVEL (em kg):**
Os produtos abaixo têm ESTOQUE GERAL 2 zerado por padrão operacional. Para eles, usar o campo ESTOQUE DISPONÍVEL:
- Azeitonas
- Cogumelos
- Catchup
- Mostarda
- Maionese
- Tomate Seco
- Pimenta Biquinho
- Molhos
- Caldo de Galinha

---

## Leitura de imagem — quando acionar o corte

Se não for possível ler todos os nomes e códigos com segurança, executar **antes de iniciar a análise**:

```
python ".claude/hooks/dividir_jornal.py" "<caminho_da_imagem>"
```

O script gera 4 seções (S1 a S4) em `hoje/secoes/`. Acionar sempre que:
- O jornal tiver mais de ~12 produtos visíveis
- Algum nome ou código estiver ilegível na imagem original
- Houver dúvida sobre preço ou código de qualquer produto

---

## Regra de miúdos

Produtos classificados como MIÚDOS pertencem a um jornal próprio e exclusivo. Não entram em jornais de outras categorias.

Os produtos abaixo **nunca** devem aparecer em nenhum jornal — aplicar Retirar se presentes, nunca gerar Colocar:
- Papilas
- Timo
- Aorta
- Omaso
- Retículo

---

## Alerta de categoria faltando

Ao final da sessão do dia, verificar se as categorias principais apareceram:
- Frango
- Suíno
- Carne Bovina
- BOA CARNE PRECOCE
- BOA CARNE
- Miúdos

Se alguma estiver ausente, emitir alerta:
> "Atenção: nenhum jornal da categoria [X] foi analisado hoje. Verifique se foi esquecido ou se não há estoque."
