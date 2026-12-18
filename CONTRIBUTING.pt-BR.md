[English](CONTRIBUTING.md) · **Português (Brasil)**

# Como contribuir

Obrigado por ajudar a manter esta lista correta. Correções, normas
publicadas, alteradas ou revogadas e sugestões de obrigações para incluir
são bem-vindas por
[GitHub Issues](https://github.com/LucasFerrazSEO/obrigacoes-legais-site-lgpd-ecommerce/issues)
ou pull request.

## Critérios de inclusão

Uma obrigação só entra na lista se tudo isto for verdade:

1. Vem de uma **norma federal brasileira** (lei, decreto ou resolução da
   ANPD) ou de um **guia oficial** de órgão federal, marcado como
   orientação.
2. A norma pode ser **lida em fonte oficial**: planalto.gov.br, gov.br
   (inclusive as páginas da ANPD) ou Diário Oficial da União (in.gov.br).
3. Ela muda **algo visível ou em funcionamento no site**: uma página, uma
   informação, um botão, um canal, um registro. Obrigação sem efeito no
   site fica de fora.
4. Cada linha cita **o artigo** que a sustenta.

Post de blog, artigo de escritório de advocacia, guia de agência e
material de curso não valem como fonte de obrigação.

## Como sugerir uma mudança

Abra uma issue ou um pull request com:

- a obrigação e a quem ela se aplica;
- a norma, o artigo e o link para o texto oficial;
- o que mudou e desde quando (data de publicação ou de vigência).

## Pull requests

1. Edite só o `data/obrigacoes.json`. As tabelas dos READMEs e os CSVs são
   gerados.
2. Use um `id` novo em kebab-case para obrigação ou norma nova. Ids
   existentes não mudam.
3. Escreva cada texto nos três idiomas (`pt`, `en`, `es`), sem o caractere
   `|`.
4. Rode `python scripts/build.py` e faça commit dos arquivos que ele
   mudar.

## Regras para as notas

- Diga o que a norma exige, com o artigo. Marque qualquer interpretação
  como leitura desta lista.
- Não prometa posição, citação por IA nem qualquer outro resultado.
- Sem link de afiliado, de escritório, de agência ou de consultor.
- Esta lista não é consultoria jurídica; as notas não devem soar como se
  fossem.
