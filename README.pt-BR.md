[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# obrigacoes-legais-site-lgpd-ecommerce

[![Conteúdo: CC BY 4.0](https://img.shields.io/badge/Conte%C3%BAdo-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/obrigacoes-legais-site-lgpd-ecommerce/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/obrigacoes-legais-site-lgpd-ecommerce/actions/workflows/validate.yml)

Lista curada das **obrigações legais do site de uma empresa brasileira**:
o que a legislação federal exige que o site mostre ou faça, do CNPJ no
rodapé ao banner de cookies. Para cada obrigação, traz a norma, o
artigo, o link para o texto oficial (Planalto, ANPD, gov.br), a quem se
aplica (todo site, quem vende online, quem coleta dado pessoal, serviço
online, fornecedor sujeito ao SAC federal, setor público), o que exigir
no site e a data da conferência. Cobre o decreto do comércio eletrônico
(Decreto 7.962/2013), o Código de Defesa do Consumidor, a lei de
afixação de preços, a LGPD com as resoluções e o guia de cookies da
ANPD, a Lei Brasileira de Inclusão (art. 63), o Marco Civil da Internet,
o novo decreto do SAC (Decreto 13.135/2026) e a Lei de Acesso à
Informação.

Criado e mantido por [Lucas Ferraz](https://lucasferraz.com), especialista em SEO e Generative Engine Optimization no Brasil, com conteúdo sob CC BY 4.0 e código sob a licença MIT. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

> **Isto não é consultoria jurídica.** É um resumo de normas federais,
> feito para quem cria ou mantém um site conferir se o básico está lá.
> Leia a própria norma e, na dúvida, consulte um advogado. Regras
> setoriais, leis estaduais e municipais e decisões judiciais não estão
> cobertas.

## Resumo rápido

| | |
|---|---|
| O que é | Lista curada das obrigações legais que mudam o que o site de uma empresa brasileira mostra ou faz, cada uma com norma, artigo, link oficial e público |
| Para quem | Desenvolvedores, profissionais de SEO, agências, donos de loja virtual e quem cria, audita ou mantém o site de uma empresa no Brasil |
| Problema que resolve | Saber, antes de o site ir ao ar ou durante uma auditoria, quais páginas, informações, botões e canais a lei federal exige e quais deles valem para aquele site |
| O que inclui | 14 normas e 39 obrigações com artigo, público e o que exigir no site em português, inglês e espanhol, os links oficiais, a lista do que ficou de fora com o motivo e o mesmo conteúdo em CSV e JSON |
| Idioma do conteúdo | Português do Brasil, com versões em inglês e espanhol |
| Superfícies relacionadas | Rodapé do site, aviso de privacidade, banner de cookies, checkout, página de produto, páginas de contato e de atendimento, página de acessibilidade |
| Limitações | Normas mudam e os tribunais as interpretam. Só normas federais. Não é consultoria jurídica. Veja [Limitações](#limitações) |
| Licença | Conteúdo CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com), agência de SEO e GEO com sede em Belo Horizonte, que atende empresas de todo o Brasil e brasileiros com empresa em qualquer país |
| Como citar | `Cite this repository` (`CITATION.cff`), ids estáveis como `arrependimento-7-dias` ou `encarregado-divulgado` |

## Sumário

- [Resumo rápido](#resumo-rápido)
- [Obrigações por público](#obrigações-por-público)
- [Quem cada coluna cobre](#quem-cada-coluna-cobre)
- [Normas conferidas](#normas-conferidas)
- [Por onde começar](#por-onde-começar)
- [Obrigações por norma](#obrigações-por-norma)
- [Avaliado e deixado de fora](#avaliado-e-deixado-de-fora)
- [Perguntas frequentes](#perguntas-frequentes)
- [Limitações](#limitações)
- [Método](#método)
- [Formatos de arquivo](#formatos-de-arquivo)
- [Repositórios relacionados](#repositórios-relacionados)
- [Como contribuir](#como-contribuir)
- [Autor](#autor)
- [Licença](#licença)

## Obrigações por público

A marca indica que a obrigação vale para aquele tipo de site. Cada
linha leva à seção da norma.

<!-- BEGIN:matrix -->
| Obrigação | Todo site | Vende online | Coleta dado | Serviço online | SAC federal | Setor público |
|---|---|---|---|---|---|---|
| [Nome empresarial e CNPJ](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 2º, I) |  | ✓ |  |  |  |  |
| [Endereço físico e eletrônico](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 2º, II) |  | ✓ |  |  |  |  |
| [Características essenciais e riscos](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 2º, III) |  | ✓ |  |  |  |  |
| [Despesas adicionais no preço](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 2º, IV) |  | ✓ |  |  |  |  |
| [Condições e restrições da oferta](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 2º, V e VI) |  | ✓ |  |  |  |  |
| [Compra coletiva](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 3º) |  | ✓ |  |  |  |  |
| [Sumário e cópia do contrato](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 4º, I e IV) |  | ✓ |  |  |  |  |
| [Correção de erros e confirmação do pedido](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 4º, II e III) |  | ✓ |  |  |  |  |
| [Atendimento eletrônico em 5 dias](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 4º, V e VI, parágrafo único) |  | ✓ |  |  |  |  |
| [Segurança no pagamento e nos dados](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 4º, VII) |  | ✓ |  |  |  |  |
| [Como exercer o arrependimento](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 5º) |  | ✓ |  |  |  |  |
| [A oferta do site obriga a empresa](#norm-cdc) (Lei 8.078/1990 (CDC), arts. 30 e 35) | ✓ |  |  |  |  |  |
| [Informação da oferta em português](#norm-cdc) (Lei 8.078/1990 (CDC), art. 31) |  | ✓ |  |  |  |  |
| [Sem publicidade enganosa ou abusiva](#norm-cdc) (Lei 8.078/1990 (CDC), arts. 36 e 37) | ✓ |  |  |  |  |  |
| [Arrependimento em 7 dias](#norm-cdc) (Lei 8.078/1990 (CDC), art. 49) |  | ✓ |  |  |  |  |
| [Oferta de crédito e venda a prazo](#norm-cdc) (Lei 8.078/1990 (CDC), art. 54-B) |  | ✓ |  |  |  |  |
| [Preço à vista junto ao produto, fonte de no mínimo doze](#norm-lei-10962-2004) (Lei 10.962/2004, art. 2º, III) |  | ✓ |  |  |  |  |
| [Desconto por prazo ou meio de pagamento](#norm-lei-10962-2004) (Lei 10.962/2004, art. 5º-A) |  | ✓ |  |  |  |  |
| [Preço legível e parcelamento completo](#norm-decreto-5903-2006) (Decreto 5.903/2006, arts. 2º, 3º, 9º e 10, parágrafo único) |  | ✓ |  |  |  |  |
| [Aviso ou política de privacidade](#norm-lgpd) (Lei 13.709/2018 (LGPD), arts. 6º, VI e 9º) |  |  | ✓ |  |  |  |
| [Base legal e consentimento](#norm-lgpd) (Lei 13.709/2018 (LGPD), arts. 7º e 8º) |  |  | ✓ |  |  |  |
| [Pedido de direitos do titular](#norm-lgpd) (Lei 13.709/2018 (LGPD), art. 18) |  |  | ✓ |  |  |  |
| [Encarregado divulgado](#norm-lgpd) (Lei 13.709/2018 (LGPD), art. 41, § 1º) |  |  | ✓ |  |  |  |
| [Dados de crianças](#norm-lgpd) (Lei 13.709/2018 (LGPD), art. 14) |  |  | ✓ |  |  |  |
| [Segurança dos dados pessoais](#norm-lgpd) (Lei 13.709/2018 (LGPD), art. 46) |  |  | ✓ |  |  |  |
| [Canal do titular na pequena empresa](#norm-anpd-res-2-2022) (Resolução CD/ANPD 2/2022, art. 11) |  |  | ✓ |  |  |  |
| [Onde e como divulgar o encarregado](#norm-anpd-res-18-2024) (Resolução CD/ANPD 18/2024, arts. 8º e 9º) |  |  | ✓ |  |  |  |
| [Banner de cookies com botão de rejeitar](#norm-anpd-guia-cookies) (Guia de cookies da ANPD (2022), seção Banners de cookies) |  |  | ✓ |  |  |  |
| [Cookies por consentimento desativados por padrão](#norm-anpd-guia-cookies) (Guia de cookies da ANPD (2022), seção Banners de cookies) |  |  | ✓ |  |  |  |
| [Política de cookies](#norm-anpd-guia-cookies) (Guia de cookies da ANPD (2022), seção Política de cookies) |  |  | ✓ |  |  |  |
| [Site acessível](#norm-lbi) (Lei 13.146/2015 (LBI), art. 63, caput) | ✓ |  |  |  |  | ✓ |
| [Símbolo de acessibilidade](#norm-lbi) (Lei 13.146/2015 (LBI), art. 63, § 1º) | ✓ |  |  |  |  | ✓ |
| [Termos claros e consentimento destacado](#norm-marco-civil) (Lei 12.965/2014 (Marco Civil da Internet), art. 7º, VIII, IX e XI) |  |  | ✓ | ✓ |  |  |
| [Guarda de registros de acesso por 6 meses](#norm-marco-civil) (Lei 12.965/2014 (Marco Civil da Internet), art. 15) |  |  |  | ✓ |  |  |
| [Padrões de segurança dos registros divulgados](#norm-decreto-8771-2016) (Decreto 8.771/2016, arts. 13 e 16) |  |  |  | ✓ |  |  |
| [Canais do SAC divulgados no site](#norm-decreto-13135-2026) (Decreto 13.135/2026 (SAC), art. 9º, II) |  |  |  |  | ✓ |  |
| [Canal eletrônico 24 h com atendimento humano](#norm-decreto-13135-2026) (Decreto 13.135/2026 (SAC), arts. 10, 12 e 21) |  |  |  |  | ✓ |  |
| [Transparência no sítio oficial](#norm-lai) (Lei 12.527/2011 (LAI), art. 8º, §§ 2º a 4º) |  |  |  |  |  | ✓ |
| [Portal público acessível com o símbolo](#norm-decreto-5296-2004) (Decreto 5.296/2004, art. 47) |  |  |  |  |  | ✓ |
<!-- END:matrix -->

## Quem cada coluna cobre

<!-- BEGIN:audiences -->
- **Todo site** (`all_sites`): qualquer site mantido por empresa com sede ou representação comercial no Brasil.
- **Vende online** (`consumer_sales`): loja virtual e qualquer site usado para oferta ou conclusão de contrato de consumo (produto ou serviço) por meio eletrônico.
- **Coleta dado** (`personal_data`): sites que tratam dado pessoal: formulário de contato ou orçamento, newsletter, cadastro, cookies de análise ou de publicidade, chat.
- **Serviço online** (`online_service`): empresa que mantém aplicação de internet de forma organizada, profissional e com fins econômicos (Marco Civil, art. 15). Leitura desta lista: site com conta, login, área de membros ou serviço usado online.
- **SAC federal** (`regulated_sac`): fornecedor regulado pelo Poder Executivo federal que se enquadra nos critérios do seu regulador e fornecedor de serviço financeiro, de pagamento ou de crédito por meio digital sob regulação ou supervisão do Banco Central (Decreto 13.135/2026).
- **Setor público** (`public_sector`): sites de órgãos e entidades públicas.
<!-- END:audiences -->

Um site pode estar em várias colunas ao mesmo tempo. Um site de empresa
com formulário de orçamento e cookies de análise está em "Todo site" e
"Coleta dado"; uma loja virtual costuma estar em "Todo site", "Vende
online" e "Coleta dado".

## Normas conferidas

<!-- BEGIN:norms -->
| Norma | Tipo | O que cobre | Conferido em |
|---|---|---|---|
| [Decreto 7.962/2013](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm) | Decreto | Decreto do comércio eletrônico: identificação, oferta, atendimento facilitado e arrependimento | 2026-12-18 |
| [Lei 8.078/1990 (CDC)](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Lei | Código de Defesa do Consumidor: oferta, publicidade, arrependimento e crédito | 2026-12-18 |
| [Lei 10.962/2004](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l10.962.htm) | Lei | Lei da afixação de preços, com a regra do comércio eletrônico incluída pela Lei 13.543/2017 | 2026-12-18 |
| [Decreto 5.903/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/decreto/d5903.htm) | Decreto | Regulamento da lei de preços, estendido ao comércio eletrônico | 2026-12-18 |
| [Lei 13.709/2018 (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm) | Lei | Lei Geral de Proteção de Dados Pessoais | 2026-12-18 |
| [Resolução CD/ANPD 2/2022](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022) | Resolução da ANPD | Regras da LGPD para agentes de tratamento de pequeno porte (ME, EPP, MEI e startups) | 2026-12-18 |
| [Resolução CD/ANPD 18/2024](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd) | Resolução da ANPD | Regulamento sobre a atuação do encarregado pelo tratamento de dados pessoais | 2026-12-18 |
| [Guia de cookies da ANPD (2022)](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-orientativo-cookies-e-protecao-de-dados-pessoais.pdf) | Guia (orientação) | Guia orientativo Cookies e proteção de dados pessoais, da ANPD | 2026-12-18 |
| [Lei 13.146/2015 (LBI)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13146.htm) | Lei | Lei Brasileira de Inclusão da Pessoa com Deficiência | 2026-12-18 |
| [Lei 12.965/2014 (Marco Civil da Internet)](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm) | Lei | Marco Civil da Internet | 2026-12-18 |
| [Decreto 8.771/2016](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8771.htm) | Decreto | Regulamento do Marco Civil: padrões de segurança de registros e dados pessoais | 2026-12-18 |
| [Decreto 13.135/2026 (SAC)](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d13135.htm) | Decreto | Regras do Serviço de Atendimento ao Consumidor (SAC), no lugar do Decreto 11.034/2022 | 2026-12-18 |
| [Lei 12.527/2011 (LAI)](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm) | Lei | Lei de Acesso à Informação | 2026-12-18 |
| [Decreto 5.296/2004](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/decreto/d5296.htm) | Decreto | Decreto de acessibilidade: portais e sites da administração pública | 2026-12-18 |
<!-- END:norms -->

## Por onde começar

1. Ache as colunas que descrevem o site [na tabela](#obrigações-por-público).
   A maioria dos sites de empresa está pelo menos em "Todo site" e
   "Coleta dado".
2. Ponha a identificação da empresa no rodapé de todas as páginas: nome
   empresarial, CNPJ, endereço físico e um canal de contato. Para quem
   vende online, isso é exigência do Decreto 7.962/2013, art. 2º; para
   qualquer empresa, também ajuda buscadores e sistemas de IA a ligar o
   site à empresa certa.
3. Escreva o aviso de privacidade com os itens do art. 9º da LGPD e
   divulgue o encarregado, ou o canal de contato da pequena empresa.
4. Revise o banner de cookies pelo guia da ANPD: botão de rejeitar tão
   fácil de ver quanto o de aceitar e cookies baseados em consentimento
   desativados por padrão.
5. Se o site vende: confira a página de produto (preço, despesas
   adicionais, parcelamento), o checkout (correção de erros,
   confirmação, contrato) e a página de trocas (arrependimento em 7 dias
   e como exercê-lo).
6. Teste a acessibilidade e ponha o símbolo de acessibilidade em
   destaque.
7. Anote a data em que conferiu cada norma. O decreto do SAC, por
   exemplo, mudou em outubro de 2026.

## Obrigações por norma

### Decreto 7.962/2013 (comércio eletrônico)

<!-- BEGIN:norm-decreto-7962-2013 -->
<a id="norm-decreto-7962-2013"></a>

**Decreto 7.962/2013**: regulamenta o CDC na contratação no comércio eletrônico. O art. 2º vale para sítios ou demais meios eletrônicos usados para oferta ou conclusão de contrato de consumo, o que inclui loja virtual e também serviço vendido online. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm>

| Obrigação | Artigo | A quem se aplica | O que exigir no site |
|---|---|---|---|
| Nome empresarial e CNPJ (`identificacao-cnpj`) | art. 2º, I | Vende online | Nome empresarial e CNPJ (ou CPF, se o vendedor for pessoa física) em local de destaque e de fácil visualização, em geral no rodapé de todas as páginas. |
| Endereço físico e eletrônico (`endereco-contato`) | art. 2º, II | Vende online | Endereço físico, e-mail e demais informações para localizar e contatar a empresa, no mesmo local de destaque. |
| Características essenciais e riscos (`caracteristicas-produto`) | art. 2º, III | Vende online | Características essenciais do produto ou serviço na página dele, incluídos os riscos à saúde e à segurança. |
| Despesas adicionais no preço (`preco-despesas`) | art. 2º, IV | Vende online | Preço com a discriminação de despesas adicionais ou acessórias, como entrega e seguro, antes de fechar a compra. |
| Condições e restrições da oferta (`condicoes-oferta`) | art. 2º, V e VI | Vende online | Modalidades de pagamento, disponibilidade, forma e prazo da entrega ou da execução do serviço e qualquer restrição à oferta, de forma clara e ostensiva. |
| Compra coletiva (`compra-coletiva`) | art. 3º | Vende online | Em compra coletiva ou modalidade análoga, também a quantidade mínima de consumidores, o prazo para usar a oferta e a identificação do responsável pelo site e do fornecedor do produto ou serviço. |
| Sumário e cópia do contrato (`resumo-contrato`) | art. 4º, I e IV | Vende online | Sumário do contrato antes da contratação, com ênfase nas cláusulas que limitam direitos, e o contrato disponível logo após a compra em meio que permita conservar e reproduzir. |
| Correção de erros e confirmação do pedido (`corrigir-erros-confirmar`) | art. 4º, II e III | Vende online | Ferramentas para identificar e corrigir erros antes de finalizar a contratação (revisão do carrinho, campos editáveis) e confirmação imediata do recebimento do pedido. |
| Atendimento eletrônico em 5 dias (`atendimento-eletronico`) | art. 4º, V e VI, parágrafo único | Vende online | Canal de atendimento em meio eletrônico para informação, dúvida, reclamação, suspensão ou cancelamento, com confirmação imediata de cada demanda pelo mesmo meio e resposta em até cinco dias. |
| Segurança no pagamento e nos dados (`seguranca-pagamento`) | art. 4º, VII | Vende online | Mecanismos de segurança eficazes para o pagamento e para o tratamento dos dados do consumidor. Na prática: HTTPS em todas as páginas e meio de pagamento que não exponha dado de cartão. *Ressalva.* HTTPS e meio de pagamento são leitura desta lista sobre o artigo. |
| Como exercer o arrependimento (`arrependimento-meios`) | art. 5º | Vende online | Informação clara e ostensiva sobre como exercer o arrependimento; arrependimento possível pela mesma ferramenta usada na compra; confirmação imediata do pedido; e comunicação à instituição financeira ou administradora do cartão para não lançar ou estornar a cobrança. |

Conferido em: 2026-12-18.
<!-- END:norm-decreto-7962-2013 -->

### Lei 8.078/1990 (Código de Defesa do Consumidor)

<!-- BEGIN:norm-cdc -->
<a id="norm-cdc"></a>

**Lei 8.078/1990 (CDC)**: lei geral do consumidor. Os artigos abaixo são os que mudam o que o site mostra: informação da oferta, oferta que obriga, publicidade enganosa, arrependimento de 7 dias na compra fora do estabelecimento e as informações exigidas na oferta de crédito ou de venda a prazo. Texto oficial: <https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm>

> **Ressalva.** O art. 49 não cita a internet. Ele vale para a contratação fora do estabelecimento comercial, e o Decreto 7.962/2013 (art. 5º) define como o direito é exercido online. O projeto que incluiria um capítulo de comércio eletrônico no Código (PL 3.514/2015) não consta no texto compilado lido na data da conferência.

| Obrigação | Artigo | A quem se aplica | O que exigir no site |
|---|---|---|---|
| A oferta do site obriga a empresa (`oferta-vincula`) | arts. 30 e 35 | Todo site | Informação ou publicidade suficientemente precisa no site integra o contrato. Manter preço, prazo e condição atualizados e tirar do ar a oferta vencida. |
| Informação da oferta em português (`informacao-portugues`) | art. 31 | Vende online | Informação correta, clara, precisa, ostensiva e em língua portuguesa sobre características, quantidade, composição, preço, garantia, validade, origem e riscos. |
| Sem publicidade enganosa ou abusiva (`publicidade-enganosa`) | arts. 36 e 37 | Todo site | Nenhuma afirmação falsa ou que induza em erro por omitir dado essencial. Guardar os dados que sustentam cada afirmação (números, prêmios, comparações), porque o anunciante precisa poder apresentá-los. |
| Arrependimento em 7 dias (`arrependimento-7-dias`) | art. 49 | Vende online | Página ou seção de trocas e devoluções dizendo que o consumidor pode desistir em 7 dias da assinatura ou do recebimento do produto ou serviço, com devolução imediata dos valores pagos, atualizados. |
| Oferta de crédito e venda a prazo (`oferta-credito`) | art. 54-B | Vende online | Quando o site oferece crédito ou venda a prazo: custo efetivo total, taxa mensal de juros e encargos de atraso, valor e número das prestações, validade da oferta (mínimo de dois dias), nome e endereço do fornecedor, inclusive o eletrônico, e o direito à liquidação antecipada. |

Conferido em: 2026-12-18.
<!-- END:norm-cdc -->

### Lei 10.962/2004 (afixação de preços)

<!-- BEGIN:norm-lei-10962-2004 -->
<a id="norm-lei-10962-2004"></a>

**Lei 10.962/2004**: define como o preço é informado ao consumidor no varejo. O art. 2º, III trata do comércio eletrônico e o art. 5º-A dos descontos por prazo ou meio de pagamento. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l10.962.htm>

> **Ressalva.** A lei diz que a fonte não pode ser inferior a doze e não diz a unidade. Também não diz se a empresa que não publica preço (serviço por orçamento) é obrigada a publicar.

| Obrigação | Artigo | A quem se aplica | O que exigir no site |
|---|---|---|---|
| Preço à vista junto ao produto, fonte de no mínimo doze (`preco-a-vista-fonte-12`) | art. 2º, III | Vende online | Preço à vista divulgado de forma ostensiva junto à imagem do produto ou à descrição do serviço, em caracteres facilmente legíveis, com fonte não inferior a doze. |
| Desconto por prazo ou meio de pagamento (`desconto-pagamento`) | art. 5º-A | Vende online | Eventual desconto em função do prazo ou do meio de pagamento (por exemplo, Pix ou à vista) informado em local e formato visíveis. |

Conferido em: 2026-12-18.
<!-- END:norm-lei-10962-2004 -->

### Decreto 5.903/2006 (regulamento da lei de preços)

<!-- BEGIN:norm-decreto-5903-2006 -->
<a id="norm-decreto-5903-2006"></a>

**Decreto 5.903/2006**: o art. 10, parágrafo único (incluído pelo Decreto 7.962/2013) faz os arts. 2º, 3º e 9º valerem no comércio eletrônico: informação de preço clara e legível, preço à vista com as condições de eventual parcelamento e a lista de práticas que contam como infração. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/decreto/d5903.htm>

| Obrigação | Artigo | A quem se aplica | O que exigir no site |
|---|---|---|---|
| Preço legível e parcelamento completo (`preco-parcelado-legivel`) | arts. 2º, 3º, 9º e 10, parágrafo único | Vende online | Preço total à vista; no parcelamento, valor total com financiamento, número, periodicidade e valor das prestações e juros. Nada de fonte, cor ou contraste que dificulte ler o preço. |

Conferido em: 2026-12-18.
<!-- END:norm-decreto-5903-2006 -->

### Lei 13.709/2018 (LGPD)

<!-- BEGIN:norm-lgpd -->
<a id="norm-lgpd"></a>

**Lei 13.709/2018 (LGPD)**: vale para quem trata dado pessoal, inclusive pelo site. A lei não usa a expressão política de privacidade, mas o art. 9º exige as informações que essa página costuma reunir, com acesso facilitado, de forma clara, adequada e ostensiva. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm>

> **Ressalva.** A Lei 15.352/2026 deu nova redação à definição de encarregado no art. 5º, VIII. O dever de divulgar identidade e contato do encarregado (art. 41) segue igual no texto compilado.

| Obrigação | Artigo | A quem se aplica | O que exigir no site |
|---|---|---|---|
| Aviso ou política de privacidade (`aviso-privacidade`) | arts. 6º, VI e 9º | Coleta dado | Página de fácil acesso com a finalidade de cada tratamento, forma e duração, identificação e contato do controlador, uso compartilhado e sua finalidade, responsabilidades dos agentes e os direitos do titular do art. 18. |
| Base legal e consentimento (`base-legal-consentimento`) | arts. 7º e 8º | Coleta dado | Cada tratamento no site precisa de base legal. Quando a base é o consentimento: finalidade determinada (autorização genérica é nula), manifestação clara do usuário, cláusula destacada se for por escrito e revogação gratuita e facilitada. |
| Pedido de direitos do titular (`direitos-titular`) | art. 18 | Coleta dado | Meio para o titular pedir confirmação, acesso, correção, eliminação, portabilidade, informação sobre compartilhamento e revogação do consentimento, sem custo. |
| Encarregado divulgado (`encarregado-divulgado`) | art. 41, § 1º | Coleta dado | Identidade e contato do encarregado divulgados de forma clara e objetiva, preferencialmente no site do controlador. |
| Dados de crianças (`dados-criancas`) | art. 14 | Coleta dado | Se o site coleta dado de criança: consentimento específico e em destaque de um dos pais ou responsável, e informação pública sobre os dados coletados, o uso e como exercer os direitos, em linguagem simples. |
| Segurança dos dados pessoais (`seguranca-dados`) | art. 46 | Coleta dado | Medidas técnicas e administrativas que protejam os dados de acesso não autorizado e de perda acidental ou ilícita: HTTPS, plataforma e plugins atualizados, acesso restrito aos envios de formulário e aos backups. *Ressalva.* Os exemplos são leitura desta lista. A lei não lista medidas específicas. |

Conferido em: 2026-12-18.
<!-- END:norm-lgpd -->

### Resolução CD/ANPD 2/2022 (agentes de pequeno porte)

<!-- BEGIN:norm-anpd-res-2-2022 -->
<a id="norm-anpd-res-2-2022"></a>

**Resolução CD/ANPD 2/2022**: flexibiliza deveres da LGPD para agentes de pequeno porte. O art. 11 dispensa a indicação de encarregado, desde que haja canal de comunicação com o titular. O art. 3º lista quem não se beneficia, como tratamento de alto risco e receita acima do limite da EPP. Texto oficial: <https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022>

> **Ressalva.** A ANPD lista esta resolução como vigente com alterações da Resolução CD/ANPD 15/2024. Leia o texto atualizado na página da ANPD antes de se apoiar em qualquer artigo.

| Obrigação | Artigo | A quem se aplica | O que exigir no site |
|---|---|---|---|
| Canal do titular na pequena empresa (`canal-pequeno-porte`) | art. 11 | Coleta dado | O agente de pequeno porte que não indicar encarregado precisa disponibilizar canal de comunicação com o titular (um e-mail ou formulário no aviso de privacidade resolve). Indicar encarregado conta como boa prática. |

Conferido em: 2026-12-18.
<!-- END:norm-anpd-res-2-2022 -->

### Resolução CD/ANPD 18/2024 (encarregado)

<!-- BEGIN:norm-anpd-res-18-2024 -->
<a id="norm-anpd-res-18-2024"></a>

**Resolução CD/ANPD 18/2024**: publicada em 16/07/2024 e listada como vigente pela ANPD. Os arts. 8º e 9º dizem como e onde a identidade e o contato do encarregado são divulgados no site. Texto oficial: <https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd>

> **Ressalva.** O link leva à lista de regulamentações da ANPD, que aponta o texto publicado no Diário Oficial da União.

| Obrigação | Artigo | A quem se aplica | O que exigir no site |
|---|---|---|---|
| Onde e como divulgar o encarregado (`encarregado-destaque`) | arts. 8º e 9º | Coleta dado | Identidade e contato do encarregado atualizados, em local de destaque e de fácil acesso no site: nome completo (ou nome empresarial e nome completo do responsável) e meio de contato que permita ao titular exercer direitos e à ANPD falar com a empresa. |

Conferido em: 2026-12-18.
<!-- END:norm-anpd-res-18-2024 -->

### Guia de cookies da ANPD (2022)

<!-- BEGIN:norm-anpd-guia-cookies -->
<a id="norm-anpd-guia-cookies"></a>

**Guia de cookies da ANPD (2022)**: versão 1.0, outubro de 2022. É guia, com boas práticas não exaustivas, e não lei: quem obriga é a LGPD. É a referência oficial para banner de cookies no Brasil. Texto oficial: <https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-orientativo-cookies-e-protecao-de-dados-pessoais.pdf>

| Obrigação | Artigo | A quem se aplica | O que exigir no site |
|---|---|---|---|
| Banner de cookies com botão de rejeitar (`banner-cookies-rejeitar`) | seção Banners de cookies | Coleta dado | Banner com botão de fácil visualização para rejeitar todos os cookies não necessários, no primeiro e no segundo nível, e link para gerenciar preferências e exercer direitos. Evitar botão único de aceite e destaque maior só para aceitar. |
| Cookies por consentimento desativados por padrão (`cookies-desativados-padrao`) | seção Banners de cookies | Coleta dado | Cookies classificados por categoria, com a finalidade de cada uma, consentimento por finalidade e cookies baseados em consentimento desativados por padrão. Cookies estritamente necessários dispensam consentimento. |
| Política de cookies (`politica-cookies`) | seção Política de cookies | Coleta dado | Informação sobre cookies em português, com meio de revogar o consentimento. Pode ser seção do aviso de privacidade, página separada ou o próprio banner: página separada é uma das opções, não exigência. |

Conferido em: 2026-12-18.
<!-- END:norm-anpd-guia-cookies -->

### Lei 13.146/2015 (Lei Brasileira de Inclusão)

<!-- BEGIN:norm-lbi -->
<a id="norm-lbi"></a>

**Lei 13.146/2015 (LBI)**: o art. 63 torna obrigatória a acessibilidade nos sites mantidos por empresas com sede ou representação comercial no País e por órgãos de governo, sem corte por porte no texto. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13146.htm>

> **Ressalva.** A lei fala em melhores práticas e diretrizes de acessibilidade adotadas internacionalmente e não cita a WCAG. Ler a WCAG como essa referência é prática corrente, não texto da lei. Não foi localizado regulamento específico do art. 63.

| Obrigação | Artigo | A quem se aplica | O que exigir no site |
|---|---|---|---|
| Site acessível (`acessibilidade-site`) | art. 63, caput | Todo site, Setor público | Informações do site acessíveis à pessoa com deficiência, conforme as melhores práticas e diretrizes adotadas internacionalmente: texto alternativo em imagens, navegação por teclado, contraste, formulários rotulados e legenda em vídeos. *Ressalva.* A lista de práticas é leitura desta lista sobre as diretrizes internacionais (WCAG). |
| Símbolo de acessibilidade (`simbolo-acessibilidade`) | art. 63, § 1º | Todo site, Setor público | Símbolo de acessibilidade em destaque, em geral no cabeçalho ou no rodapé, com link para uma página que descreva os recursos de acessibilidade do site. *Ressalva.* A lei pede só o símbolo em destaque. A posição e a página do link são leitura desta lista. |

Conferido em: 2026-12-18. Saiba mais: <https://lucasferrazseo.com/blog/sites-para-empresas/acessibilidade-em-sites/>
<!-- END:norm-lbi -->

### Lei 12.965/2014 (Marco Civil da Internet)

<!-- BEGIN:norm-marco-civil -->
<a id="norm-marco-civil"></a>

**Lei 12.965/2014 (Marco Civil da Internet)**: define direitos do usuário (art. 7º) e o dever do provedor de aplicações de guardar registros de acesso (art. 15). Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm>

> **Ressalva.** O art. 15 não fala em login nem em área de membros. O critério é a pessoa jurídica que exerce a atividade de provedor de aplicações de forma organizada, profissional e com fins econômicos. Se um site institucional simples se enquadra é questão de interpretação; o público usado aqui é leitura desta lista.

| Obrigação | Artigo | A quem se aplica | O que exigir no site |
|---|---|---|---|
| Termos claros e consentimento destacado (`informacao-coleta-dados`) | art. 7º, VIII, IX e XI | Coleta dado, Serviço online | Informação clara e completa sobre coleta, uso, armazenamento e proteção dos dados pessoais, políticas de uso públicas e claras e consentimento sobre o tratamento de dados destacado das demais cláusulas. |
| Guarda de registros de acesso por 6 meses (`guarda-registros-6-meses`) | art. 15 | Serviço online | Registros de acesso à aplicação (IP, data e hora) guardados por seis meses, sob sigilo, em ambiente controlado e de segurança. É obrigação de infraestrutura, não texto visível: conferir a retenção de logs da hospedagem e da plataforma. |

Conferido em: 2026-12-18.
<!-- END:norm-marco-civil -->

### Decreto 8.771/2016 (regulamento do Marco Civil)

<!-- BEGIN:norm-decreto-8771-2016 -->
<a id="norm-decreto-8771-2016"></a>

**Decreto 8.771/2016**: o art. 13 define padrões de segurança para o provedor que guarda registros e dados pessoais (controle estrito de acesso, autenticação, inventário de acessos, criptografia ou equivalente) e o art. 16 pede a divulgação desses padrões, preferencialmente no site. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8771.htm>

| Obrigação | Artigo | A quem se aplica | O que exigir no site |
|---|---|---|---|
| Padrões de segurança dos registros divulgados (`padroes-seguranca-divulgados`) | arts. 13 e 16 | Serviço online | Controle estrito de acesso, autenticação, inventário de acessos e criptografia ou equivalente para registros e dados pessoais, e descrição clara desses padrões, preferencialmente no site, respeitado o segredo empresarial. |

Conferido em: 2026-12-18.
<!-- END:norm-decreto-8771-2016 -->

### Decreto 13.135/2026 (SAC)

<!-- BEGIN:norm-decreto-13135-2026 -->
<a id="norm-decreto-13135-2026"></a>

**Decreto 13.135/2026 (SAC)**: decreto de 9/10/2026, publicado no Diário Oficial da União de 13/10/2026 e em vigor vinte dias depois da publicação. O art. 24 revoga o Decreto 11.034/2022. Não vale para toda empresa: só para os fornecedores do art. 1º, parágrafo único. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d13135.htm>

> **Ressalva.** O decreto não lista setores. Se um fornecedor está sujeito depende dos critérios do seu regulador (por exemplo, as agências de telecomunicações, energia, saúde suplementar ou aviação) ou da supervisão do Banco Central.

| Obrigação | Artigo | A quem se aplica | O que exigir no site |
|---|---|---|---|
| Canais do SAC divulgados no site (`sac-divulgado-site`) | art. 9º, II | SAC federal | Os canais do SAC e as informações para usá-los divulgados de forma clara no site, nos aplicativos e nos demais meios digitais usados para divulgar, ofertar, contratar ou fornecer. |
| Canal eletrônico 24 h com atendimento humano (`sac-canal-eletronico`) | arts. 10, 12 e 21 | SAC federal | Ao menos um canal eletrônico amplamente divulgado, funcionando 24 horas por dia, sete dias por semana, com atendimento em tempo real por pessoa humana das 8h às 20h todos os dias, acessível à pessoa com deficiência, e demanda não urgente respondida em até sete dias corridos. |

Conferido em: 2026-12-18.
<!-- END:norm-decreto-13135-2026 -->

### Lei 12.527/2011 (Lei de Acesso à Informação)

<!-- BEGIN:norm-lai -->
<a id="norm-lai"></a>

**Lei 12.527/2011 (LAI)**: o art. 8º obriga órgãos e entidades públicas a divulgar informações em sítios oficiais e lista o que esses sites devem ter. Municípios com até 10.000 habitantes ficam dispensados da divulgação na internet do § 2º, mantida a divulgação em tempo real da execução orçamentária e financeira. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm>

| Obrigação | Artigo | A quem se aplica | O que exigir no site |
|---|---|---|---|
| Transparência no sítio oficial (`lai-sitio-oficial`) | art. 8º, §§ 2º a 4º | Setor público | Ferramenta de pesquisa de conteúdo, relatórios em diversos formatos, inclusive abertos, acesso automatizado legível por máquina, indicação dos formatos usados, autenticidade e integridade, informação atualizada, instruções de contato e acessibilidade para a pessoa com deficiência. |

Conferido em: 2026-12-18.
<!-- END:norm-lai -->

### Decreto 5.296/2004 (acessibilidade na administração pública)

<!-- BEGIN:norm-decreto-5296-2004 -->
<a id="norm-decreto-5296-2004"></a>

**Decreto 5.296/2004**: o art. 47 torna obrigatória a acessibilidade nos portais e sites da administração pública e pede o símbolo de acessibilidade nas páginas de entrada. O texto de 2004 cita só a deficiência visual; a LBI (art. 63) é mais ampla. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/decreto/d5296.htm>

| Obrigação | Artigo | A quem se aplica | O que exigir no site |
|---|---|---|---|
| Portal público acessível com o símbolo (`acessibilidade-administracao-publica`) | art. 47 | Setor público | Acessibilidade nos portais e sites da administração pública e símbolo de acessibilidade nas páginas de entrada. |

Conferido em: 2026-12-18.
<!-- END:norm-decreto-5296-2004 -->

## Avaliado e deixado de fora

Normas e temas pesquisados que não entraram na lista, com o motivo.

<!-- BEGIN:excluded -->
| Norma ou tema | Por que ficou de fora |
|---|---|
| Decreto 11.034/2022 (SAC) | Revogado pelo Decreto 13.135/2026 (art. 24), que está na lista. Guias que ainda citam o Decreto 11.034 estão desatualizados. |
| PL 3.514/2015 (CDC e comércio eletrônico) | É projeto de lei, não lei. O texto não consta no CDC compilado lido na data da conferência. |
| CDC, art. 33 | Trata de oferta por telefone e reembolso postal e de chamada telefônica onerosa. Não muda o que o site mostra. |
| Lei 12.741/2012 (tributos ao consumidor) | O valor aproximado dos tributos vai no documento fiscal ou em painel no estabelecimento, não em uma página do site. |
| Medida Provisória 1.393/2026 | Altera as multas do art. 57 do CDC. Não tem efeito no que o site mostra, e a situação dela (convertida em lei ou não) não foi conferida. |
| eMAG (Modelo de Acessibilidade em Governo Eletrônico) | Modelo de referência para sites do governo federal. O texto e a versão em vigor não foram lidos em fonte oficial na data da conferência. |
| Lei 14.129/2021 (Governo Digital) | Os artigos sobre sites públicos não foram lidos em detalhe na data da conferência. Previsto para uma próxima versão. |
| Leis estaduais e municipais | Vários estados e municípios têm regras próprias de consumo e de acessibilidade. Esta lista cobre só normas federais. |
| Regras de setor (saúde, finanças, profissões regulamentadas) | Regras setoriais (vigilância sanitária, Banco Central, conselhos profissionais) somam exigências a estas. As regras de publicidade dos conselhos profissionais estão no repositório irmão publicidade-profissoes-regulamentadas. |
<!-- END:excluded -->

## Perguntas frequentes

**Todo site de empresa precisa de política de privacidade?**
A LGPD não usa esse nome, mas todo site que trata dado pessoal
(formulário de contato, newsletter, cookies de análise ou de
publicidade) precisa dar acesso facilitado às informações do art. 9º:
finalidade, duração, controlador e contato, compartilhamento,
responsabilidades e direitos. A página de aviso de privacidade é o
caminho usual.

**Site que só apresenta serviços, sem venda online, precisa do CNPJ no
rodapé?**
O Decreto 7.962/2013 exige para sites usados na oferta ou conclusão de
contrato de consumo. O site puramente institucional não aparece no
decreto, mas mostrar nome empresarial, CNPJ e endereço custa pouco e
tira a dúvida quando o site recebe pedido ou orçamento.

**O banner de cookies é obrigatório por lei?**
A LGPD exige base legal para cada tratamento; para cookies não
necessários, em geral é o consentimento. O guia da ANPD descreve como o
banner deve coletá-lo. O guia em si não é lei: a exigência vem da LGPD,
e o banner é o meio prático de cumpri-la.

**A regra de acessibilidade vale para pequena empresa?**
O art. 63 da Lei Brasileira de Inclusão alcança sites mantidos por
empresas com sede ou representação comercial no País e não tem corte
por porte no texto.

**O decreto do SAC vale para a minha empresa?**
Só se a empresa for fornecedora regulada pelo Poder Executivo federal e
se enquadrar nos critérios do seu regulador, ou se oferecer serviço
financeiro, de pagamento ou de crédito por meio digital sob supervisão
do Banco Central. A maioria das empresas fica de fora; quem vende online
continua devendo o atendimento do Decreto 7.962/2013.

**Posso usar esta lista com meus clientes?**
Sim, inclusive comercialmente, desde que cite a fonte (CC BY 4.0).

## Limitações

- Não é consultoria jurídica e não substitui a leitura da norma nem a
  consulta a um advogado.
- Cada norma foi lida em fonte oficial na data da conferência. Leis e
  decretos mudam: o decreto do SAC foi substituído em outubro de 2026, a
  LGPD foi alterada em 2026 e a ANPD segue publicando regulamentos.
- Só normas federais. Leis estaduais e municipais, regras setoriais
  (vigilância sanitária, Banco Central, conselhos profissionais) e
  decisões judiciais não estão cobertas.
- A coluna "O que exigir no site" é uma leitura prática do artigo.
  Quando a leitura vai além do texto, a linha avisa.
- O público do art. 15 do Marco Civil (serviço online) é leitura desta
  lista; a lei não fala em login nem em área de membros.
- Obrigações sem efeito no site (documento fiscal, multas, processos
  internos) estão fora do escopo.

## Método

1. A lista de normas partiu das regras federais sobre venda online,
   publicidade, preço, dado pessoal, acessibilidade, uso da internet,
   atendimento ao consumidor e transparência pública.
2. Cada norma foi lida no texto oficial do planalto.gov.br ou nas
   páginas da ANPD no gov.br, na versão compilada quando existe. Blog,
   artigo de escritório e guia de agência não serviram como fonte de
   obrigação.
3. Ficaram só os artigos que mudam o que o site mostra ou faz, cada um
   com o público a que se aplica.
4. O que não se confirmou em fonte oficial ficou de fora ou foi escrito
   com ressalva, e está em
   [Avaliado e deixado de fora](#avaliado-e-deixado-de-fora).

Última conferência: 2026-12-18.

## Formatos de arquivo

| Arquivo | O que contém |
|---|---|
| [`data/obrigacoes.json`](data/obrigacoes.json) | Fonte única da lista: públicos, normas, obrigações e o que ficou de fora, em português, inglês e espanhol |
| [`data/obrigacoes.csv`](data/obrigacoes.csv) | Uma linha por obrigação, gerada do JSON, para planilha e auditoria |
| [`data/normas.csv`](data/normas.csv) | Uma linha por norma, com o link oficial |
| [`scripts/build.py`](scripts/build.py) | Valida o JSON (inclusive que todo link de norma está em domínio oficial) e gera os CSVs e as tabelas dos três READMEs. Só a biblioteca padrão do Python |

Para mudar a lista, edite o JSON e rode:

```
python scripts/build.py
```

O GitHub Actions roda `python scripts/build.py --check` em todo push e
pull request e falha se os CSVs ou os READMEs estiverem desatualizados.

## Repositórios relacionados

Outros repositórios abertos do mesmo autor:

- [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas): regras de publicidade dos conselhos profissionais brasileiros (OAB, CFM, CFO e outros) para site, SEO, avaliações e anúncios, a camada setorial por cima desta lista.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 checklists verificáveis para criar e manter sites, cada item ligado à documentação primária.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): modelos de JSON-LD para empresas de serviço brasileiras, úteis para marcar a identificação da empresa que esta lista pede.

## Como contribuir

Correções, normas publicadas, alteradas ou revogadas e sugestões de
obrigações para incluir são bem-vindas. Veja
[CONTRIBUTING.pt-BR.md](CONTRIBUTING.pt-BR.md) com os critérios e o
formato.

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, criação de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

O conteúdo da lista (tabelas, notas, CSV e JSON) está sob
[Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt-br),
veja [LICENSE](LICENSE). O script está sob a licença MIT, veja
[LICENSE-CODE](LICENSE-CODE). As leis, decretos, resoluções e guias
citados são textos oficiais do governo brasileiro.
