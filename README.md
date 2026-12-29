# Dashboard Gerencial de Vendas — Power BI

Projeto da formação **Power BI Analyst** da [DIO](https://www.dio.me/), desenvolvido por **Rodrigo Andrade** ([github.com/R82andrade](https://github.com/R82andrade)).

O desafio pede a modificação de um relatório criativo adequando-o a um template, com **matriz de descrição de vendas**, **botões de navegação**, **estilização dos visuais** e uma **página de storytelling apresentável ao cliente**. Este repositório entrega esse relatório em três páginas, construído sobre a amostra **Financial Sample** fornecida no curso.

## Objetivo

Transformar a base de vendas em um relatório gerencial que responda, em poucos segundos de leitura, a três perguntas:

1. **Quanto a empresa vendeu e lucrou no período?** (KPIs da visão executiva)
2. **Onde o resultado nasce — e onde ele vaza?** (matriz segmento × país, com vendas, lucro e margem)
3. **O que fazer com essa informação?** (storytelling com conclusões e recomendações acionáveis para o cliente)

## Base de dados

**Financial Sample** — amostra do curso, em [`dados/Financial Sample.xlsx`](dados/Financial%20Sample.xlsx):

| Característica | Valor |
| --- | --- |
| Registros | 700 |
| Período | setembro/2013 a dezembro/2014 |
| Países | Canadá, EUA, França, Alemanha e México |
| Segmentos | Government, Small Business, Enterprise, Midmarket e Channel Partners |
| Produtos | 6 (Amarilla, Carretera, Montana, Paseo, Velo e VTT) |
| Colunas por registro | segmento, país, produto, faixa de desconto, unidades vendidas, preços, vendas brutas, descontos, vendas líquidas, custo (COGS), lucro e data |

Observação de leitura: 2013 contém apenas setembro a dezembro na base, portanto comparações anuais diretas (2013 × 2014) não são válidas.

## Ferramentas

- **Power BI** — construção do relatório: template, botões de navegação entre páginas (ação *Navegação de página* e indicadores/bookmarks), visual de matriz e formatação condicional.
- **Python (pandas + matplotlib)** — conferência independente dos números e geração das prévias das páginas em [`dashboard_gerencial.py`](dashboard_gerencial.py), garantindo que cada valor exibido bate com a base.

## Estrutura do repositório

```
.
├── README.md                  # este arquivo
├── dashboard_gerencial.py     # cálculo dos indicadores e geração das 3 páginas
├── dados/
│   └── Financial Sample.xlsx  # amostra de vendas do curso
└── imagens/
    ├── 01_capa_navegacao.png  # capa/template com botões de navegação
    ├── 02_visao_executiva.png # KPIs + matriz de descrição de vendas
    └── 03_storytelling.png    # conclusões e recomendações ao cliente
```

## Template e estilização

Todas as páginas seguem o mesmo template, no tamanho **1792 × 1008**:

- fundo claro (`#eef4f6`) com faixa superior azul-petróleo e dourada;
- azul-petróleo (`#0f7d86`) como cor principal, azul-marinho (`#12344d`) para títulos e dourado (`#d9a84e`) como destaque;
- cartões brancos de cantos arredondados, letra grande e hierarquia fixa: kicker, título, subtítulo com a leitura da página, conteúdo e rodapé com a fonte;
- vermelho reservado exclusivamente para prejuízo/margem negativa, para o alerta ser lido de imediato.

## Principais descobertas

Números calculados diretamente da base (700 registros, set/2013 a dez/2014):

- **Vendas totais de US$ 118,7 milhões** e **lucro de US$ 16,9 milhões**, margem de **14,2%**.
- O segmento **Government** sustenta o resultado: US$ 52,5 mi em vendas (44,2% do total) e US$ 11,39 mi de lucro — **65,0% de todo o lucro positivo**. É a força do negócio e o maior risco de concentração.
- **Enterprise** é o alerta do relatório: vende US$ 19,6 mi e fecha com **prejuízo de US$ 0,61 mi** (margem de −3,1%), negativo **nos cinco países** — o pior resultado é nos EUA (−4,0%, −US$ 0,18 mi).
- **Small Business** vende muito (US$ 42,4 mi, 35,7% do total) com margem baixa: **9,8%**. É onde há mais dinheiro parado em volume sem rentabilidade proporcional.
- **Channel Partners** (margem de **73,1%**) e **Midmarket** (**27,7%**) são os segmentos mais rentáveis, mas somam apenas **US$ 4,2 mi** em vendas — eficiência alta em escala pequena, a validar antes de expandir.
- Os países vendem valores parecidos (EUA US$ 25,0 mi; Canadá US$ 24,9 mi; França US$ 24,4 mi; Alemanha US$ 23,5 mi; México US$ 20,9 mi), mas a rentabilidade separa o resultado: **Alemanha (15,7%) e França (15,5%)** têm as melhores margens, enquanto os **EUA, líderes em vendas, têm a menor margem (12,0%)**.
- **Desconto alto corrói a margem:** os registros com faixa de desconto **High** têm margem de apenas **9,1%**, contra **17,9%** nos de desconto **Low** — leitura que ajuda a explicar o prejuízo do Enterprise e a margem baixa do Small Business.

### Matriz de descrição de vendas (resumo por segmento)

| Segmento | Vendas (US$ mi) | Lucro (US$ mi) | Margem | Participação nas vendas |
| --- | ---: | ---: | ---: | ---: |
| Government | 52,50 | 11,39 | 21,7% | 44,2% |
| Small Business | 42,43 | 4,14 | 9,8% | 35,7% |
| Enterprise | 19,61 | −0,61 | −3,1% | 16,5% |
| Midmarket | 2,38 | 0,66 | 27,7% | 2,0% |
| Channel Partners | 1,80 | 1,32 | 73,1% | 1,5% |
| **Total** | **118,73** | **16,89** | **14,2%** | **100%** |

A matriz completa, célula a célula (segmento × país, com vendas, lucro e margem), está na página 2 do relatório, abaixo.

## As páginas do relatório

### Página 1 — Capa e navegação

![Capa e navegação do Dashboard Gerencial](imagens/01_capa_navegacao.png)

A capa apresenta o relatório dentro do template e concentra a navegação em **três botões grandes** — **Visão Executiva**, **Matriz de Vendas** e **Storytelling** — cada um com a descrição do que o leitor encontra ao clicar. No Power BI, os botões usam a ação de **navegação entre páginas** (o botão da matriz aponta para a página 2 com indicador/bookmark na seção da matriz). Os KPIs de abertura (vendas, lucro e margem) e o contexto da base (700 registros, período, países e segmentos) já situam o cliente antes do primeiro clique.

### Página 2 — Visão executiva e matriz de descrição de vendas

![Visão executiva e matriz de descrição de vendas](imagens/02_visao_executiva.png)

No topo, os KPIs do período e os dois números que resumem a história: **Government com 65,0% do lucro positivo** e **Enterprise com −US$ 0,61 mi**. Abaixo, a **matriz de descrição de vendas**: linhas por segmento (ordenadas por vendas), colunas por país (ordenadas por margem, da Alemanha aos EUA) e, em cada célula, **vendas, lucro e margem** calculados da base. A **formatação condicional em heatmap** colore as células pela margem — vermelho para prejuízo, dourado para margem baixa e azul-petróleo para margem alta — de modo que a linha vermelha do Enterprise, a faixa dourada do Small Business e o azul intenso do Channel Partners são lidos antes mesmo dos números. A coluna e a linha de total fecham a matriz em US$ 118,73 mi de vendas e US$ 16,89 mi de lucro.

### Página 3 — Storytelling para o cliente

![Storytelling: conclusões e recomendações](imagens/03_storytelling.png)

Página pensada para ser apresentada: à esquerda, as **três conclusões** em linguagem de negócio (Government sustenta o resultado; Enterprise vende muito e perde dinheiro; desconto alto corrói a margem), sempre com o número que sustenta cada afirmação. À direita, **quatro recomendações acionáveis**: travar o desconto do Enterprise com meta de margem ≥ 0% no trimestre; proteger o Government reduzindo a dependência de 65%; testar a expansão de Channel Partners e Midmarket em piloto controlado; e corrigir preço onde há volume sem margem (EUA e Small Business), usando a matriz segmento × país como rotina mensal. O rodapé quantifica o valor de corrigir a rota em cenários ilustrativos sobre a base atual — Enterprise no zero vale +US$ 0,61 mi; Small Business na margem média de 14,2%, +US$ 1,89 mi; EUA na margem média, +US$ 0,57 mi — cenários separados, não somáveis e sem caráter de previsão.

## Como reproduzir

**No Power BI Desktop**

1. Importe [`dados/Financial Sample.xlsx`](dados/Financial%20Sample.xlsx) em **Obter dados → Pasta de trabalho do Excel**.
2. Crie as medidas DAX:
   - `Vendas = SUM('Financial Sample'[Sales])`
   - `Lucro = SUM('Financial Sample'[Profit])`
   - `Margem = DIVIDE([Lucro], [Vendas])`
3. Aplique o template: fundo claro, azul-petróleo e dourado, cartões de KPI e títulos grandes, no tamanho de página 1792 × 1008.
4. Na capa, insira os três botões (**Inserir → Botões**) e configure a ação de cada um como **Navegação de página** para a página correspondente (para a matriz, crie um indicador/bookmark na página 2).
5. Na página 2, monte o visual **Matriz** com `Segment` nas linhas, `Country` nas colunas e as medidas `Vendas`, `Lucro` e `Margem` nos valores; ative a **formatação condicional** (escala de cores) sobre a margem.
6. Na página 3, monte os cartões de conclusão e recomendação com caixas de texto sobre o mesmo template.

**Conferência dos números fora do Power BI**

```bash
pip install pandas matplotlib openpyxl
python3 dashboard_gerencial.py
```

O script recalcula todos os indicadores a partir da base, imprime as matrizes de vendas, lucro e margem no terminal, valida os totais (700 registros; US$ 118.726.350,26 em vendas; US$ 16.893.702,26 em lucro) e regenera as três páginas em `imagens/`.

## Descrição para o formulário da DIO

> Dashboard Gerencial de Vendas no Power BI, a partir da base Financial Sample (700 registros, set/2013 a dez/2014). O relatório foi adequado a um template próprio (fundo claro, azul-petróleo e dourado) em três páginas: capa com botões de navegação para Visão Executiva, Matriz de Vendas e Storytelling; visão executiva com KPIs (vendas de US$ 118,7 mi, lucro de US$ 16,9 mi e margem de 14,2%) e matriz de descrição de vendas por segmento × país, com vendas, lucro e margem em cada célula e formatação condicional em heatmap; e página de storytelling apresentável ao cliente, com conclusões e recomendações acionáveis. Principais achados: Government concentra 65% do lucro positivo (US$ 11,39 mi), Enterprise tem prejuízo de US$ 0,61 mi nos cinco países e o desconto alto reduz a margem de 17,9% para 9,1%. Um script em Python confere os números e regenera as páginas do relatório.

## Autor

**Rodrigo Andrade** — desenvolvedor Python júnior em transição para dados e BI.
GitHub: [github.com/R82andrade](https://github.com/R82andrade)
