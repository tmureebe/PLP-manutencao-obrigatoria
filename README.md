# Modelo de proposição legislativa cidadã

A [**Engenharia Legislativa Aberta**](https://tmureebe.github.io/catalogo-legislativo-brasil/) é uma iniciativa cidadã para escrever, discutir e aperfeiçoar propostas legislativas em público. Qualquer pessoa ou grupo pode usar este modelo para publicar uma **minuta** (uma versão preliminar do texto legislativo) e convidar outras pessoas a revisá-la.

Você mantém **uma proposta por repositório** na sua conta do GitHub. Ali ficam o texto, o histórico das versões e as discussões. Você decide quais sugestões incorporar.

Para que os leitores encontrem propostas de diferentes autores em uma só busca, o **Catálogo Legislativo Brasil** reúne as fichas das minutas e aponta para o texto integral em cada repositório. A participação no catálogo é opcional.

**[Criar minha primeira proposta pelo navegador](docs/guia.md)** · [Pesquisar propostas no catálogo](https://tmureebe.github.io/catalogo-legislativo-brasil/#consulta)

## Como a colaboração funciona na prática

Na [minuta de exemplo](texto.md), o art. 1º propõe que o município divulgue os horários e serviços das bibliotecas públicas. Imagine que uma moradora queira saber onde consultar essas informações.

- Em **Issues**, ela pode abrir uma discussão sobre os canais de divulgação.
- Em uma **pull request**, pode sugerir que o artigo especifique “no site da prefeitura e na entrada de cada biblioteca”. Se a sugestão for aceita, qualquer pessoa poderá comparar a nova redação com a anterior no histórico.
- Com **Fork**, ela pode criar uma cópia vinculada à original e desenvolver uma alternativa. Essa versão também pode ter uma entrada própria no catálogo.

## Como publicar sua proposta

1. Selecione **Use this template → Create a new repository** e crie um repositório público na sua conta.
2. Na sua cópia, substitua o exemplo em [`texto.md`](texto.md) pelo título, pelos artigos e pela justificação da sua proposta.
3. No [gerador de fichas](https://tmureebe.github.io/catalogo-legislativo-brasil/gerador.html), preencha ou importe o título, a ementa (resumo da medida), a autoria, o tema, o tipo, a esfera e a situação. Substitua a ficha de exemplo em [`proposicao.json`](proposicao.json) pela ficha gerada, mantendo o arquivo ao lado de `texto.md` na raiz do repositório.
4. Use [`README.modelo.md`](README.modelo.md) para substituir este `README.md` por uma apresentação do problema e das medidas que você propõe.
5. Confira a validação em **Actions → Validar proposição**. Para participar do catálogo, adicione o tópico `proposicao-legislativa-br` em **About → Topics**.

O [guia ilustrado](docs/guia.md) detalha cada etapa. Cada *commit* registra uma versão que você pode consultar em **History**.

## Como o catálogo reúne as propostas

O catálogo procura periodicamente repositórios públicos com o tópico e verifica os arquivos segundo [critérios técnicos públicos](https://tmureebe.github.io/catalogo-legislativo-brasil/criterios.html), sem avaliar o mérito político da proposta. Após a indexação pelo GitHub e a coleta, a ficha pode ser encontrada por tema, tipo, esfera, autoria e situação. O resultado leva à versão exata do texto consultada no seu repositório.

Para sair do catálogo, remova o tópico. A mudança aparece após a atualização do índice e o texto continua no seu repositório. O [código do catálogo](https://github.com/tmureebe/catalogo-legislativo-brasil) é aberto, o que permite criar catálogos independentes a partir das mesmas propostas.

**A inclusão no catálogo não inicia a tramitação legislativa.** A autoria e a situação são autodeclaradas. A apresentação formal da proposta segue as regras da casa legislativa competente.

## Validação e licença

O arquivo [`schema.json`](schema.json) define os campos e valores aceitos na versão 1 da ficha. Compare a [ficha do projeto de lei sobre bibliotecas](proposicao.json) com a [ficha de uma proposta de emenda à Constituição (PEC)](docs/exemplo-pec.json). O validador também aceita a denominação “Proposta de emenda” usada nas fichas antigas de PEC.

Para executar a mesma verificação do GitHub Actions no seu computador, rode `python3 validar.py` na pasta do repositório.

O material do modelo usa a licença [Apache 2.0](LICENSE). Ao criar sua própria proposição, identifique a licença que deseja aplicar ao seu texto.
