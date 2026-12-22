# Custeio, gestão dos ativos e manutenção essencial

Esta é uma **proposta cidadã de projeto de lei complementar (PLP) federal** em fase de rascunho. A minuta propõe alterar a Lei de Responsabilidade Fiscal (LRF).

[**Leia a minuta e a justificação**](texto.md) · [PDF](docs/minuta/PLP_sustentabilidade.pdf) · [ODT editável](docs/minuta/PLP_sustentabilidade.odt) · [Estudos e cálculos](docs/estudos/README.md)

## Ementa proposta

Altera a Lei Complementar nº 101, de 4 de maio de 2000, para disciplinar a avaliação do custeio de investimentos e serviços públicos, a gestão dos ativos ao longo de sua vida útil e a proteção da manutenção essencial.

| Campo | Informação |
| --- | --- |
| Autoria | Thiago M Carrijo |
| Tema | Finanças públicas |
| Tipo | Projeto de lei complementar |
| Esfera | Federal |
| Situação | Rascunho |
| Localidade | Brasil — âmbito nacional |

## Por que esta proposta foi criada

Uma prefeitura pode ter dinheiro para comprar um ônibus escolar e ainda assim não conseguir pagar o motorista, o combustível e as revisões de uma nova linha. Se o dinheiro sair da manutenção da frota em uso, os alunos das rotas atuais também podem ficar sem transporte.

A minuta separa duas decisões. Para substituir um ônibus, a prefeitura compararia o custo da troca com o de manter o veículo em circulação. Para abrir uma rota, demonstraria como pagar as despesas adicionais sem comprometer as linhas existentes.

## O que a proposta prevê

- **Calcular o custo de funcionamento antes da aprovação.** O ente público estimaria as despesas ao longo da vida útil do bem e demonstraria quanto ainda pode gastar a cada ano, descontados os compromissos já assumidos e a manutenção essencial.
- **Ajustar a revisão ao risco.** Uma reposição rotineira de baixo risco poderia ter registro simplificado. Projetos de alto risco ou cuja falha ameace um serviço essencial exigiriam revisão técnica individual e independente.
- **Proteger a manutenção essencial.** Antes de destinar recursos da manutenção essencial a uma expansão discricionária, o ente teria de demonstrar que há verba suficiente para conservar o patrimônio e manter os serviços críticos.
- **Acompanhar o serviço prestado.** Os responsáveis publicariam indicadores como a frequência e a duração das interrupções. Se uma meta de continuidade fosse descumprida ou houvesse deterioração relevante, teriam até 30 dias para divulgar um plano de correção. As medidas urgentes seriam imediatas.
- **Apoiar os municípios e avaliar os efeitos da lei.** A União ofereceria ferramentas de cálculo, dados de custos e capacitação. A cada quatro anos, avaliaria também o tempo de análise e o abandono de projetos.

## Texto e participação

- Consulte o [texto integral e a justificação](texto.md), o [arquivo LaTeX](docs/minuta/PLP_sustentabilidade.tex) e a [ficha da proposição](proposicao.json).
- Veja o [guia de leitura por artigo e página](docs/minuta/README.md), com os pontos para revisão legislativa. A minuta ainda não inclui estimativa de impacto fiscal.
- Use a aba [Issues](https://github.com/tmureebe/PLP-manutencao-obrigatoria/issues) para discutir um dispositivo ou os cálculos. Para sugerir outra redação, envie uma [pull request](https://github.com/tmureebe/PLP-manutencao-obrigatoria/pulls).

## Estudos de teoria dos jogos

**Os estudos examinam redações anteriores.** O artigo e a solução numérica tratam da primeira minuta. A nota técnica analisa a alternativa que serviu de base à consolidação. As simulações e as referências aos artigos correspondem a essas versões.

| Estudo em PDF | Questão examinada |
| --- | --- |
| [Expansão e manutenção de ativos e serviços públicos](docs/estudos/PLP_formalizacao_teoria_dos_jogos.pdf) | Em que condições reservar recursos para manutenção aumenta ou reduz o bem-estar da população? |
| [Quando a expansão é aprovada?](docs/estudos/PLP_solucao_teoria_dos_jogos.pdf) | Como as decisões do proponente e de quem aprova o orçamento afetam a chance de expansão no exemplo numérico? |
| [Como selecionar projetos que o ente consegue manter](docs/estudos/Nota_mecanismo.pdf) | Quando a revisão prévia desestimula a omissão de custos e compensa a despesa de verificar as propostas? |

Os [arquivos LaTeX e programas em Python](docs/estudos/README.md) permitem reproduzir os cálculos. Para validar a ficha e o texto segundo o modelo do [Catálogo Legislativo Brasil](https://tmureebe.github.io/catalogo-legislativo-brasil/), execute `python3 validar.py` na raiz do repositório.

## Licença

- **Textos:** A minuta, sua justificação, este README e os estudos estão sob a licença [Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](LICENSE-CC-BY-4.0.txt). Você pode copiar, divulgar e adaptar, inclusive para apresentar a proposta, desde que cite a autoria (Thiago M Carrijo), inclua o link para a licença e indique se fez mudanças.
- **Código e modelo:** O modelo do repositório e sua infraestrutura (código, esquema, guia de uso e exemplos), bem como os programas em Python dos estudos, seguem a licença [Apache 2.0](LICENSE).
