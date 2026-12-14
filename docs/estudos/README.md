# Estudos sobre expansão e manutenção de serviços públicos

A [minuta atual](../../texto.md) incorpora mudanças posteriores aos três estudos. Leia as remissões aos artigos e os resultados de cada simulação no contexto da versão analisada. Os números são exemplos do modelo e não estimam o impacto fiscal do texto atual.

| Estudo | Redação analisada | Arquivos | Verificação |
| --- | --- | --- | --- |
| Expansão e manutenção de ativos e serviços públicos | Primeira minuta | [PDF · 25 páginas](PLP_formalizacao_teoria_dos_jogos.pdf) · [LaTeX](PLP_formalizacao_teoria_dos_jogos.tex) | [Exemplos do artigo](verificar_resultados_gerais.py) |
| Quando a expansão é aprovada? | Primeira minuta | [PDF · 7 páginas](PLP_solucao_teoria_dos_jogos.pdf) · [LaTeX](PLP_solucao_teoria_dos_jogos.tex) | [Solução numérica](verificar_solucao_plp.py) |
| Como selecionar projetos que o ente consegue manter | Minuta alternativa anterior à consolidação | [PDF · 6 páginas](Nota_mecanismo.pdf) · [LaTeX](Nota_mecanismo.tex) | [Revisão e incentivos](verificar_mecanismo.py) |

## Como reproduzir os cálculos

Na raiz do repositório, execute os comandos abaixo com Python 3. Os programas usam apenas a biblioteca padrão. Mantenha as verificações internas habilitadas, sem a opção `-O`.

```sh
python3 docs/estudos/verificar_resultados_gerais.py
python3 docs/estudos/verificar_solucao_plp.py
python3 docs/estudos/verificar_mecanismo.py
```

1. O primeiro programa confere os exemplos do artigo, inclusive os casos em que a reserva de recursos impede a compra. Os testes cobrem conjuntos finitos de casos e complementam as demonstrações.
2. O segundo reproduz os cálculos dos equilíbrios para o exemplo do apêndice do artigo. Compare as probabilidades de aprovação e o bem-estar com os resultados da solução numérica.
3. O terceiro compara as taxas de revisão da nota técnica e testa como os custos de análise afetam os resultados. A taxa escolhida na simulação depende das hipóteses do exemplo.

## Como gerar os PDFs

Cada arquivo LaTeX é independente. Em uma instalação do TeX Live com os pacotes usados pelos documentos, execute `pdflatex` três vezes para o artigo e duas vezes para cada nota. O [guia da minuta](../minuta/README.md) orienta a leitura do PLP consolidado.
