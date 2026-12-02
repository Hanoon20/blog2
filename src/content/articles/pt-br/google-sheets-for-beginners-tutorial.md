---
title: "Google Sheets para iniciantes: tutorial completo passo a passo"
description: "Primeira vez no Google Sheets? Aprenda o básico em um só guia: dados, fórmulas, formatação, ordenação, filtros, compartilhamento e atalhos que economizam tempo."
category: google-sheets
image: /images/google-sheets-for-beginners-tutorial.png
imageAlt: "Ilustração de capa de um tutorial de Google Sheets para iniciantes com uma planilha, uma fórmula de soma e uma barra de formatação."
tags: ["tutorial de Google Sheets", "iniciantes", "planilhas", "estudantes"]
publishedDate: 2026-11-30
seoTitle: "Google Sheets para iniciantes: tutorial passo a passo"
seoDescription: "Aprenda Google Sheets do zero: dados, SOMA e MÉDIA, formatação, ordenação, filtros, compartilhamento e atalhos. Guia claro para estudantes e profissionais."
featured: true
status: published
---
O Google Sheets é uma planilha gratuita que funciona no navegador. Você pode usá-lo para controlar um orçamento, anotar as notas de um curso, administrar um pequeno negócio ou compartilhar uma lista de tarefas com a equipe. Como ele salva sozinho e fica online, você abre o mesmo arquivo no celular, no notebook ou no computador do trabalho.

Este tutorial leva você de uma planilha em branco até uma tabela útil e fácil de compartilhar. Não é preciso ter experiência.

## Passo 1: crie sua primeira planilha

1. Acesse **sheets.google.com** e entre com uma conta Google.
2. Clique em **Planilha em branco**.
3. Clique em "Planilha sem título", no canto superior esquerdo, e dê um nome claro, por exemplo `Notas da turma`.

Uma planilha é uma grade. Cada quadradinho é uma **célula**, cada linha horizontal é uma **linha** (1, 2, 3) e cada linha vertical é uma **coluna** (A, B, C). O endereço de uma célula é a coluna seguida da linha, como `B2`.

## Passo 2: digite os dados

Clique em uma célula e digite. Pressione **Enter** para descer ou **Tab** para ir à direita. Digite esta tabela a partir de **A1**:

| Nome | Matemática | Ciências | Total | Média |
|---|---|---|---|---|
| Asha | 78 | 85 | | |
| Ben | 64 | 72 | | |
| Chen | 91 | 88 | | |

Coloque os títulos na primeira linha, um dado por célula e nenhuma linha vazia dentro da tabela. Assim, ordenar, filtrar e usar fórmulas funcionará corretamente.

## Passo 3: suas primeiras fórmulas

Toda fórmula começa com `=`. Clique em **D2** e digite:

```text
=SOMA(B2:C2)
```

Pressione Enter. O resultado é **163** (78 + 85). Agora clique em **E2** e digite:

```text
=MÉDIA(B2:C2)
```

O resultado é **81,5**. Para copiar a fórmula para baixo, selecione D2:E2 e arraste o quadradinho do canto inferior direito até a linha 4. O Sheets ajusta as referências de cada linha automaticamente. Você deve ver:

| Nome | Total | Média |
|---|---|---|
| Asha | 163 | 81,5 |
| Ben | 136 | 68 |
| Chen | 179 | 89,5 |

Experimente mais algumas:

```text
=MÁXIMO(B2:B4)      → 91, a maior nota de Matemática
=MÍNIMO(B2:B4)      → 64, a menor nota de Matemática
=ARRED(MÉDIA(B2:B4); 1)   → 77,7, a média da turma em Matemática
```

<div class="callout">

**Importante:** os nomes das funções e o separador de argumentos dependem do idioma e da configuração regional da planilha. No Brasil, o separador costuma ser o ponto e vírgula (`;`). Se uma fórmula der erro de análise, tente trocar `;` por `,`.

</div>

## Passo 4: formate para facilitar a leitura

- Selecione a linha de títulos e clique em **Negrito** (ou Ctrl + B).
- Use **Formato → Número** para exibir moeda, porcentagem ou datas.
- Use o botão de **cor de preenchimento** para destacar o cabeçalho.
- Clique duas vezes na linha entre duas letras de coluna para ajustar a largura automaticamente.

## Passo 5: congele a linha de títulos

Quando a tabela fica longa, os títulos somem ao rolar a página. Clique em **Ver → Congelar → 1 linha** para mantê-los visíveis.

## Passo 6: ordene e filtre

- **Ordenar:** selecione a tabela e escolha **Dados → Classificar intervalo → Opções avançadas de classificação de intervalo**. Marque "Os dados têm linha de cabeçalho" e ordene por Total de Z a A para ver primeiro o melhor resultado.
- **Filtrar:** selecione a tabela e clique em **Dados → Criar um filtro**. Aparecem setas nos títulos para mostrar apenas certas linhas.

## Passo 7: destaque com formatação condicional

Para pintar de vermelho os totais abaixo de 140, selecione **D2:D4**, escolha **Formato → Formatação condicional**, defina a regra **É menor que** `140`, escolha um preenchimento vermelho e clique em **Concluído**. O 136 do Ben fica destacado.

## Passo 8: compartilhe a planilha

Clique no botão verde **Compartilhar**, digite um e-mail e escolha uma função:

| Função | Pode editar? |
|---|---|
| Leitor | Não, só leitura |
| Comentarista | Pode comentar, mas não altera os dados |
| Editor | Sim, edição completa |

Se cometer um erro, use **Arquivo → Histórico de versões → Ver histórico de versões** para voltar a uma cópia anterior.

## Atalhos que valem a pena

| Windows | Mac | O que faz |
|---|---|---|
| Ctrl + Z | Cmd + Z | Desfazer |
| Ctrl + C / V | Cmd + C / V | Copiar e colar |
| Ctrl + Shift + V | Cmd + Shift + V | Colar somente os valores |
| Ctrl + ; | Cmd + ; | Inserir a data de hoje |
| Ctrl + Espaço | Ctrl + Espaço | Selecionar a coluna |
| Shift + Espaço | Shift + Espaço | Selecionar a linha |

## Erros comuns de iniciantes

- **Digitar números com símbolos** (como `R$ 50`). Digite 50 e formate a célula.
- **Mesclar células** dentro de uma tabela de dados. Isso atrapalha a ordenação e as fórmulas.
- **Deixar linhas vazias** no meio da tabela.
- **Digitar o resultado em vez da fórmula.** O número não será atualizado quando os dados mudarem.

## O que aprender depois

Quando estiver à vontade, veja as [10 funções que todo dono de pequeno negócio deveria conhecer](/google-sheets/google-sheets-functions-small-business/) e as [12 fórmulas de Excel para quem está começando no trabalho](/excel/excel-basic-formulas-for-beginners/) (ambos em inglês).
