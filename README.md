**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# obrigacoes-legais-site-lgpd-ecommerce

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/obrigacoes-legais-site-lgpd-ecommerce/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/obrigacoes-legais-site-lgpd-ecommerce/actions/workflows/validate.yml)

A curated list of the **legal requirements for the website of a Brazilian
company**: what federal law asks a site to show or do, from the CNPJ in
the footer to the cookie banner. For each requirement it gives the norm,
the article, the link to the official text (Planalto, ANPD, gov.br), who
it applies to (every site, online sales, sites that collect personal
data, online services, suppliers under the federal SAC rules, the public
sector), what to have on the site and the date of the check. It covers
the e-commerce decree (Decree 7,962/2013), the Consumer Protection Code,
the price display law, the LGPD with the ANPD resolutions and cookie
guidance, the Brazilian Inclusion Law (art. 63), the Marco Civil da
Internet, the new SAC decree (Decree 13,135/2026) and the Access to
Information Law.

Created and maintained by [Lucas Ferraz](https://lucasferraz.com), SEO and Generative Engine Optimization specialist in Brazil, with content under CC BY 4.0 and code under the MIT license. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

> **This is not legal advice.** It is a summary of federal norms, written
> to help whoever builds or runs a website check that the basics are
> there. Read the norm itself and, when in doubt, ask a lawyer. Sector
> rules, state and city laws and court decisions are not covered.

## At a glance

| | |
|---|---|
| What it is | Curated list of the legal requirements that change what a Brazilian business website shows or does, each with norm, article, official link and audience |
| Who it is for | Web developers, SEO professionals, agencies, online store owners and anyone who builds, audits or runs a website for a company in Brazil |
| Problem it solves | Knowing, before a site goes live or during an audit, which pages, information, buttons and channels federal law requires, and which of them apply to the site at hand |
| What it includes | 14 norms and 39 requirements with article, audience and what to have on the site in Portuguese, English and Spanish, the official links, a list of what was left out with the reason, and the same content in CSV and JSON |
| Content language | Brazilian Portuguese, with English and Spanish versions |
| Related surfaces | Website footer, privacy notice, cookie banner, checkout, product pages, contact and customer service pages, accessibility statement |
| Limitations | Norms change and courts interpret them. Federal norms only. Not legal advice. See [Limitations](#limitations) |
| License | Content CC BY 4.0, code MIT |
| Author | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), founder of [Lucas Ferraz SEO](https://lucasferrazseo.com), an SEO and GEO agency based in Belo Horizonte, Brazil, that serves companies across Brazil and Brazilians with a business in any country |
| How to cite | `Cite this repository` (`CITATION.cff`), stable ids such as `arrependimento-7-dias` or `encarregado-divulgado` |

## Contents

- [At a glance](#at-a-glance)
- [Requirements by audience](#requirements-by-audience)
- [Who each column covers](#who-each-column-covers)
- [Norms checked](#norms-checked)
- [Where to start](#where-to-start)
- [Requirements by norm](#requirements-by-norm)
- [Evaluated and left out](#evaluated-and-left-out)
- [FAQ](#faq)
- [Limitations](#limitations)
- [Method](#method)
- [File formats](#file-formats)
- [Related repositories](#related-repositories)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

## Requirements by audience

A check mark means the requirement applies to that kind of site. Each
row links to the section of its norm.

<!-- BEGIN:matrix -->
| Requirement | Every site | Sells online | Collects data | Online service | Federal SAC | Public sector |
|---|---|---|---|---|---|---|
| [Company name and CNPJ](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 2º, I) |  | ✓ |  |  |  |  |
| [Physical and electronic address](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 2º, II) |  | ✓ |  |  |  |  |
| [Essential features and risks](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 2º, III) |  | ✓ |  |  |  |  |
| [Extra costs in the price](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 2º, IV) |  | ✓ |  |  |  |  |
| [Full terms and restrictions of the offer](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 2º, V e VI) |  | ✓ |  |  |  |  |
| [Group buying offers](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 3º) |  | ✓ |  |  |  |  |
| [Contract summary and copy](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 4º, I e IV) |  | ✓ |  |  |  |  |
| [Error correction and order confirmation](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 4º, II e III) |  | ✓ |  |  |  |  |
| [Online customer service in 5 days](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 4º, V e VI, parágrafo único) |  | ✓ |  |  |  |  |
| [Secure payment and data handling](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 4º, VII) |  | ✓ |  |  |  |  |
| [How to withdraw from the purchase](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 5º) |  | ✓ |  |  |  |  |
| [The offer on the site binds the company](#norm-cdc) (Lei 8.078/1990 (CDC), arts. 30 e 35) | ✓ |  |  |  |  |  |
| [Offer information in Portuguese](#norm-cdc) (Lei 8.078/1990 (CDC), art. 31) |  | ✓ |  |  |  |  |
| [No misleading or abusive advertising](#norm-cdc) (Lei 8.078/1990 (CDC), arts. 36 e 37) | ✓ |  |  |  |  |  |
| [7-day right of withdrawal](#norm-cdc) (Lei 8.078/1990 (CDC), art. 49) |  | ✓ |  |  |  |  |
| [Credit and installment offers](#norm-cdc) (Lei 8.078/1990 (CDC), art. 54-B) |  | ✓ |  |  |  |  |
| [Cash price next to the product, font 12 or larger](#norm-lei-10962-2004) (Lei 10.962/2004, art. 2º, III) |  | ✓ |  |  |  |  |
| [Discounts by payment method or term](#norm-lei-10962-2004) (Lei 10.962/2004, art. 5º-A) |  | ✓ |  |  |  |  |
| [Legible price and full installment terms](#norm-decreto-5903-2006) (Decreto 5.903/2006, arts. 2º, 3º, 9º e 10, parágrafo único) |  | ✓ |  |  |  |  |
| [Privacy notice](#norm-lgpd) (Lei 13.709/2018 (LGPD), arts. 6º, VI e 9º) |  |  | ✓ |  |  |  |
| [Legal basis and consent](#norm-lgpd) (Lei 13.709/2018 (LGPD), arts. 7º e 8º) |  |  | ✓ |  |  |  |
| [Data subject rights request](#norm-lgpd) (Lei 13.709/2018 (LGPD), art. 18) |  |  | ✓ |  |  |  |
| [Data protection officer published](#norm-lgpd) (Lei 13.709/2018 (LGPD), art. 41, § 1º) |  |  | ✓ |  |  |  |
| [Children's data](#norm-lgpd) (Lei 13.709/2018 (LGPD), art. 14) |  |  | ✓ |  |  |  |
| [Security of personal data](#norm-lgpd) (Lei 13.709/2018 (LGPD), art. 46) |  |  | ✓ |  |  |  |
| [Contact channel for small companies](#norm-anpd-res-2-2022) (Resolução CD/ANPD 2/2022, art. 11) |  |  | ✓ |  |  |  |
| [Where and how to publish the officer](#norm-anpd-res-18-2024) (Resolução CD/ANPD 18/2024, arts. 8º e 9º) |  |  | ✓ |  |  |  |
| [Cookie banner with a reject button](#norm-anpd-guia-cookies) (Guia de cookies da ANPD (2022), seção Banners de cookies) |  |  | ✓ |  |  |  |
| [Consent-based cookies off by default](#norm-anpd-guia-cookies) (Guia de cookies da ANPD (2022), seção Banners de cookies) |  |  | ✓ |  |  |  |
| [Cookie policy](#norm-anpd-guia-cookies) (Guia de cookies da ANPD (2022), seção Política de cookies) |  |  | ✓ |  |  |  |
| [Accessible website](#norm-lbi) (Lei 13.146/2015 (LBI), art. 63, caput) | ✓ |  |  |  |  | ✓ |
| [Accessibility symbol](#norm-lbi) (Lei 13.146/2015 (LBI), art. 63, § 1º) | ✓ |  |  |  |  | ✓ |
| [Clear data terms and highlighted consent](#norm-marco-civil) (Lei 12.965/2014 (Marco Civil da Internet), art. 7º, VIII, IX e XI) |  |  | ✓ | ✓ |  |  |
| [Keep access logs for 6 months](#norm-marco-civil) (Lei 12.965/2014 (Marco Civil da Internet), art. 15) |  |  |  | ✓ |  |  |
| [Security standards for logs, published](#norm-decreto-8771-2016) (Decreto 8.771/2016, arts. 13 e 16) |  |  |  | ✓ |  |  |
| [SAC channels published on the site](#norm-decreto-13135-2026) (Decreto 13.135/2026 (SAC), art. 9º, II) |  |  |  |  | ✓ |  |
| [24/7 electronic channel with human service](#norm-decreto-13135-2026) (Decreto 13.135/2026 (SAC), arts. 10, 12 e 21) |  |  |  |  | ✓ |  |
| [Transparency on official websites](#norm-lai) (Lei 12.527/2011 (LAI), art. 8º, §§ 2º a 4º) |  |  |  |  |  | ✓ |
| [Accessible public portals with the symbol](#norm-decreto-5296-2004) (Decreto 5.296/2004, art. 47) |  |  |  |  |  | ✓ |
<!-- END:matrix -->

## Who each column covers

<!-- BEGIN:audiences -->
- **Every site** (`all_sites`): any website kept by a company with headquarters or commercial representation in Brazil.
- **Sells online** (`consumer_sales`): online stores and any site used to offer or close a consumer contract (product or service) by electronic means.
- **Collects data** (`personal_data`): sites that process personal data: contact or quote forms, newsletter, account, analytics or advertising cookies, chat.
- **Online service** (`online_service`): companies that run an internet application in an organized, professional way with economic purposes (Marco Civil art. 15). Reading of this list: sites with accounts, login, a members area or a service used online.
- **Federal SAC** (`regulated_sac`): suppliers regulated by the federal Executive that meet the criteria of their regulator, and suppliers of financial, payment or credit services through digital means under Central Bank regulation or supervision (Decree 13,135/2026).
- **Public sector** (`public_sector`): sites of public bodies and entities.
<!-- END:audiences -->

A site can fall into several columns at once. A company site with a
quote form and analytics cookies is in "Every site" and "Collects data";
an online store is usually in "Every site", "Sells online" and "Collects
data".

## Norms checked

<!-- BEGIN:norms -->
| Norm | Type | What it covers | Checked |
|---|---|---|---|
| [Decreto 7.962/2013](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm) | Decree | E-commerce decree: identification, offer, easy customer service and right of withdrawal | 2026-12-18 |
| [Lei 8.078/1990 (CDC)](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Law | Consumer Protection Code: offer, advertising, withdrawal and credit | 2026-12-18 |
| [Lei 10.962/2004](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l10.962.htm) | Law | Price display law, with the e-commerce rule added by Law 13,543/2017 | 2026-12-18 |
| [Decreto 5.903/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/decreto/d5903.htm) | Decree | Regulation of the price display law, extended to e-commerce | 2026-12-18 |
| [Lei 13.709/2018 (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm) | Law | Brazilian General Data Protection Law | 2026-12-18 |
| [Resolução CD/ANPD 2/2022](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022) | ANPD resolution | LGPD rules for small processing agents (micro and small companies, MEI and startups) | 2026-12-18 |
| [Resolução CD/ANPD 18/2024](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd) | ANPD resolution | Regulation on the role of the data protection officer (encarregado) | 2026-12-18 |
| [Guia de cookies da ANPD (2022)](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-orientativo-cookies-e-protecao-de-dados-pessoais.pdf) | Guidance (not binding) | ANPD guidance on cookies and personal data protection | 2026-12-18 |
| [Lei 13.146/2015 (LBI)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13146.htm) | Law | Brazilian Inclusion Law (Statute of Persons with Disabilities) | 2026-12-18 |
| [Lei 12.965/2014 (Marco Civil da Internet)](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm) | Law | Brazilian Civil Rights Framework for the Internet | 2026-12-18 |
| [Decreto 8.771/2016](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8771.htm) | Decree | Regulation of the Marco Civil: security standards for logs and personal data | 2026-12-18 |
| [Decreto 13.135/2026 (SAC)](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d13135.htm) | Decree | Customer service (SAC) rules, which replaced Decree 11,034/2022 | 2026-12-18 |
| [Lei 12.527/2011 (LAI)](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm) | Law | Access to Information Law | 2026-12-18 |
| [Decreto 5.296/2004](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/decreto/d5296.htm) | Decree | Accessibility decree: websites of the public administration | 2026-12-18 |
<!-- END:norms -->

## Where to start

1. Find the columns that describe the site in
   [the table](#requirements-by-audience). Most company sites are at
   least in "Every site" and "Collects data".
2. Put the company identification in the footer of every page: legal
   name, CNPJ, physical address and a contact channel. For online sales
   this is a requirement of Decree 7,962/2013, art. 2; for any company
   it also helps search engines and AI systems connect the site to the
   right business.
3. Write the privacy notice with the items of LGPD art. 9 and publish the
   data protection officer, or the contact channel of a small company.
4. Review the cookie banner against the ANPD guidance: a reject button
   as easy to see as the accept button, and consent-based cookies off
   by default.
5. If the site sells: check product pages (price, extra costs,
   installments), checkout (error correction, confirmation, contract)
   and the returns page (7-day withdrawal and how to exercise it).
6. Test accessibility and add the accessibility symbol in a prominent
   place.
7. Write down the date you checked each norm. The SAC decree, for
   instance, changed in October 2026.

## Requirements by norm

### Decreto 7.962/2013 (e-commerce)

<!-- BEGIN:norm-decreto-7962-2013 -->
<a id="norm-decreto-7962-2013"></a>

**Decreto 7.962/2013**: regulates the Consumer Protection Code for contracts made online. Art. 2 applies to websites or other electronic means used to offer or close a consumer contract, which covers online stores and also services sold online. Official text: <https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm>

| Requirement | Article | Applies to | What to have on the site |
|---|---|---|---|
| Company name and CNPJ (`identificacao-cnpj`) | art. 2º, I | Sells online | Legal company name and CNPJ (or CPF, for an individual seller) in a prominent, easy-to-see place, usually the footer of every page. |
| Physical and electronic address (`endereco-contato`) | art. 2º, II | Sells online | Physical address, e-mail and the other information needed to locate and contact the company, in the same prominent place. |
| Essential features and risks (`caracteristicas-produto`) | art. 2º, III | Sells online | Essential features of the product or service on its page, including risks to health and safety. |
| Extra costs in the price (`preco-despesas`) | art. 2º, IV | Sells online | Price with any additional or accessory costs shown separately, such as delivery and insurance, before the purchase is closed. |
| Full terms and restrictions of the offer (`condicoes-oferta`) | art. 2º, V e VI | Sells online | Payment methods, availability, delivery or service terms and deadlines, and any restriction on the offer, in a clear and conspicuous way. |
| Group buying offers (`compra-coletiva`) | art. 3º | Sells online | In group buying or similar offers, also the minimum number of buyers, the deadline to use the offer and the identification of both the site operator and the supplier of the product or service. |
| Contract summary and copy (`resumo-contrato`) | art. 4º, I e IV | Sells online | A summary of the contract before the purchase, highlighting clauses that limit rights, and the full contract available right after the purchase in a format that can be saved and reproduced. |
| Error correction and order confirmation (`corrigir-erros-confirmar`) | art. 4º, II e III | Sells online | Tools to spot and fix input errors before the purchase is finished (cart review, editable fields) and immediate confirmation that the order was received. |
| Online customer service in 5 days (`atendimento-eletronico`) | art. 4º, V e VI, parágrafo único | Sells online | An effective online service channel for information, questions, complaints, suspension or cancellation, with immediate confirmation of each request by the same means and an answer within five days. |
| Secure payment and data handling (`seguranca-pagamento`) | art. 4º, VII | Sells online | Effective security mechanisms for payment and for the consumer's data. In practice: HTTPS on every page and a payment provider that does not expose card data. *Caveat.* HTTPS and the payment provider are this list's reading of the article. |
| How to withdraw from the purchase (`arrependimento-meios`) | art. 5º | Sells online | Clear, conspicuous information on how to withdraw; withdrawal possible through the same tool used to buy; immediate confirmation of the request; and notice to the card issuer or payment provider so the charge is not made or is reversed. |

Checked on: 2026-12-18.
<!-- END:norm-decreto-7962-2013 -->

### Lei 8.078/1990 (Consumer Protection Code)

<!-- BEGIN:norm-cdc -->
<a id="norm-cdc"></a>

**Lei 8.078/1990 (CDC)**: the general consumer law. The articles below are the ones that change what a website shows: information in the offer, binding offer, misleading advertising, the 7-day withdrawal for purchases made outside the store and the information required when credit or payment in installments is offered. Official text: <https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm>

> **Caveat.** Art. 49 does not mention the internet. It applies to any contract made outside the commercial establishment, and Decree 7,962/2013 (art. 5) sets how the right is exercised online. The bill that would add an e-commerce chapter to the Code (PL 3,514/2015) is not in the consolidated text read on the check date.

| Requirement | Article | Applies to | What to have on the site |
|---|---|---|---|
| The offer on the site binds the company (`oferta-vincula`) | arts. 30 e 35 | Every site | Any sufficiently precise information or advertising on the site becomes part of the contract. Keep prices, deadlines and conditions up to date and remove expired offers. |
| Offer information in Portuguese (`informacao-portugues`) | art. 31 | Sells online | Correct, clear, precise and conspicuous information in Portuguese on features, quantity, composition, price, warranty, expiry date, origin and risks. |
| No misleading or abusive advertising (`publicidade-enganosa`) | arts. 36 e 37 | Every site | No claim that is false or that misleads by omission of an essential fact. Keep the data that backs each claim (numbers, awards, comparisons), because the advertiser must be able to show it. |
| 7-day right of withdrawal (`arrependimento-7-dias`) | art. 49 | Sells online | Page or section on returns and exchanges stating that the consumer may withdraw within 7 days of signing or of receiving the product or service, with immediate refund of any amount paid, adjusted for inflation. |
| Credit and installment offers (`oferta-credito`) | art. 54-B | Sells online | When the site offers credit or payment in installments: total effective cost, monthly interest rate and late charges, amount and number of installments, validity of the offer (at least two days), the supplier's name and address including the e-mail, and the right to early payment. |

Checked on: 2026-12-18.
<!-- END:norm-cdc -->

### Lei 10.962/2004 (price display)

<!-- BEGIN:norm-lei-10962-2004 -->
<a id="norm-lei-10962-2004"></a>

**Lei 10.962/2004**: sets how retail prices are shown to consumers. Art. 2, III deals with e-commerce and art. 5-A with discounts by payment term or method. Official text: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l10.962.htm>

> **Caveat.** The law says the font size cannot be smaller than twelve and does not name the unit. It also does not say whether a company that does not publish prices (quote-based services) must publish them.

| Requirement | Article | Applies to | What to have on the site |
|---|---|---|---|
| Cash price next to the product, font 12 or larger (`preco-a-vista-fonte-12`) | art. 2º, III | Sells online | Cash price shown conspicuously next to the product image or the service description, in easily legible characters with a font size not smaller than twelve. |
| Discounts by payment method or term (`desconto-pagamento`) | art. 5º-A | Sells online | Any discount given for the payment term or method (for example Pix or cash) shown in a visible place and format. |

Checked on: 2026-12-18.
<!-- END:norm-lei-10962-2004 -->

### Decreto 5.903/2006 (price display regulation)

<!-- BEGIN:norm-decreto-5903-2006 -->
<a id="norm-decreto-5903-2006"></a>

**Decreto 5.903/2006**: art. 10, sole paragraph (added by Decree 7,962/2013) makes arts. 2, 3 and 9 apply to e-commerce: clear and legible price information, the cash price with the terms of any installment plan, and a list of practices that count as an infringement. Official text: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/decreto/d5903.htm>

| Requirement | Article | Applies to | What to have on the site |
|---|---|---|---|
| Legible price and full installment terms (`preco-parcelado-legivel`) | arts. 2º, 3º, 9º e 10, parágrafo único | Sells online | Total cash price; in installment plans, total amount with financing, number, frequency and value of the installments and interest. No font, color or contrast that makes the price hard to read. |

Checked on: 2026-12-18.
<!-- END:norm-decreto-5903-2006 -->

### Lei 13.709/2018 (LGPD)

<!-- BEGIN:norm-lgpd -->
<a id="norm-lgpd"></a>

**Lei 13.709/2018 (LGPD)**: applies to anyone who processes personal data, including through a website. It does not use the expression privacy policy, but art. 9 requires the information that such a page usually holds, in an easy-to-access, clear and conspicuous way. Official text: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm>

> **Caveat.** Law 15,352/2026 gave a new wording to the definition of the data protection officer (encarregado) in art. 5, VIII. The duty to publish the officer's identity and contact (art. 41) is unchanged in the consolidated text.

| Requirement | Article | Applies to | What to have on the site |
|---|---|---|---|
| Privacy notice (`aviso-privacidade`) | arts. 6º, VI e 9º | Collects data | Easy-to-reach page with the purpose of each processing, how and for how long data is kept, who the controller is and how to contact it, data sharing and its purpose, the agents' responsibilities and the data subject's rights under art. 18. |
| Legal basis and consent (`base-legal-consentimento`) | arts. 7º e 8º | Collects data | Each processing on the site needs a legal basis. When it is consent: a specific purpose (generic authorizations are void), a clear act by the user, a highlighted clause if written, and a free, easy way to withdraw it. |
| Data subject rights request (`direitos-titular`) | art. 18 | Collects data | A way for the data subject to ask for confirmation, access, correction, deletion, portability, information on sharing and withdrawal of consent, at no cost. |
| Data protection officer published (`encarregado-divulgado`) | art. 41, § 1º | Collects data | Identity and contact of the data protection officer published clearly and objectively, preferably on the controller's website. |
| Children's data (`dados-criancas`) | art. 14 | Collects data | If the site collects children's data: specific, highlighted consent from a parent or guardian, and public information on the data collected, how it is used and how to exercise rights, in simple language. |
| Security of personal data (`seguranca-dados`) | art. 46 | Collects data | Technical and administrative measures that protect data from unauthorized access and accidental or unlawful loss: HTTPS, updated platform and plugins, restricted access to form submissions and backups. *Caveat.* The examples are this list's reading. The law does not list specific measures. |

Checked on: 2026-12-18.
<!-- END:norm-lgpd -->

### Resolução CD/ANPD 2/2022 (small processing agents)

<!-- BEGIN:norm-anpd-res-2-2022 -->
<a id="norm-anpd-res-2-2022"></a>

**Resolução CD/ANPD 2/2022**: eases some LGPD duties for small agents. Art. 11 exempts them from appointing a data protection officer, as long as they keep a communication channel with data subjects. Art. 3 lists who does not benefit, such as high-risk processing and revenue above the small company limit. Official text: <https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022>

> **Caveat.** The ANPD lists this resolution as in force with changes made by Resolution CD/ANPD 15/2024. Read the consolidated text on the ANPD page before relying on any article.

| Requirement | Article | Applies to | What to have on the site |
|---|---|---|---|
| Contact channel for small companies (`canal-pequeno-porte`) | art. 11 | Collects data | A small agent that does not appoint a data protection officer must still offer a communication channel for data subjects (an e-mail or form in the privacy notice works). Appointing an officer counts as good practice. |

Checked on: 2026-12-18.
<!-- END:norm-anpd-res-2-2022 -->

### Resolução CD/ANPD 18/2024 (data protection officer)

<!-- BEGIN:norm-anpd-res-18-2024 -->
<a id="norm-anpd-res-18-2024"></a>

**Resolução CD/ANPD 18/2024**: published on 16 July 2024 and listed as in force by the ANPD. Arts. 8 and 9 say how and where the officer's identity and contact are published on the website. Official text: <https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd>

> **Caveat.** The link goes to the ANPD list of regulations, which links the text published in the Diário Oficial da União.

| Requirement | Article | Applies to | What to have on the site |
|---|---|---|---|
| Where and how to publish the officer (`encarregado-destaque`) | arts. 8º e 9º | Collects data | Identity and contact of the officer kept up to date, in a prominent, easy-to-access place on the website: full name (or company name and the responsible person's full name) and contact means that allow data subjects to exercise rights and the ANPD to reach the company. |

Checked on: 2026-12-18.
<!-- END:norm-anpd-res-18-2024 -->

### ANPD cookie guidance (2022)

<!-- BEGIN:norm-anpd-guia-cookies -->
<a id="norm-anpd-guia-cookies"></a>

**Guia de cookies da ANPD (2022)**: version 1.0, October 2022. It is guidance with non-exhaustive good practices, not a law: what binds is the LGPD. It is the official reference for cookie banners in Brazil. Official text: <https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-orientativo-cookies-e-protecao-de-dados-pessoais.pdf>

| Requirement | Article | Applies to | What to have on the site |
|---|---|---|---|
| Cookie banner with a reject button (`banner-cookies-rejeitar`) | seção Banners de cookies | Collects data | Banner with an easy-to-see button to reject all non-necessary cookies, at the first and second levels, and a link to manage preferences and exercise rights. Avoid a single accept button and avoid giving more emphasis to accepting. |
| Consent-based cookies off by default (`cookies-desativados-padrao`) | seção Banners de cookies | Collects data | Cookies grouped by category, with the purpose of each, consent per purpose and consent-based cookies disabled by default. Strictly necessary cookies do not need consent. |
| Cookie policy (`politica-cookies`) | seção Política de cookies | Collects data | Cookie information in Portuguese, with a way to withdraw consent. It can be a section of the privacy notice, a separate page or the banner itself: a separate page is one of the options, not a requirement. |

Checked on: 2026-12-18.
<!-- END:norm-anpd-guia-cookies -->

### Lei 13.146/2015 (Brazilian Inclusion Law)

<!-- BEGIN:norm-lbi -->
<a id="norm-lbi"></a>

**Lei 13.146/2015 (LBI)**: art. 63 makes accessibility mandatory on websites kept by companies with headquarters or commercial representation in Brazil and by government bodies, with no cut by company size in the text. Official text: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13146.htm>

> **Caveat.** The law refers to the accessibility practices and guidelines adopted internationally and does not name WCAG. Reading WCAG as that reference is common practice, not the text of the law. No regulation specific to art. 63 was found.

| Requirement | Article | Applies to | What to have on the site |
|---|---|---|---|
| Accessible website (`acessibilidade-site`) | art. 63, caput | Every site, Public sector | Information on the site accessible to persons with disabilities, following the best practices and guidelines adopted internationally: text alternatives for images, keyboard navigation, contrast, labeled forms and captions on videos. *Caveat.* The list of practices is this list's reading of the international guidelines (WCAG). |
| Accessibility symbol (`simbolo-acessibilidade`) | art. 63, § 1º | Every site, Public sector | Accessibility symbol in a prominent place, usually in the header or footer, linking to a page that describes the site's accessibility features. *Caveat.* The law asks only for the symbol in a prominent place. The position and the linked page are this list's reading. |

Checked on: 2026-12-18. Learn more (Brazilian Portuguese): <https://lucasferrazseo.com/blog/sites-para-empresas/acessibilidade-em-sites/>
<!-- END:norm-lbi -->

### Lei 12.965/2014 (Marco Civil da Internet)

<!-- BEGIN:norm-marco-civil -->
<a id="norm-marco-civil"></a>

**Lei 12.965/2014 (Marco Civil da Internet)**: sets users' rights (art. 7) and the duty of application providers to keep access logs (art. 15). Official text: <https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm>

> **Caveat.** Art. 15 does not mention login or members areas. Its test is a legal entity running an internet application in an organized, professional way with economic purposes. Whether a simple institutional site meets that test is a matter of interpretation; the audience used here is this list's reading.

| Requirement | Article | Applies to | What to have on the site |
|---|---|---|---|
| Clear data terms and highlighted consent (`informacao-coleta-dados`) | art. 7º, VIII, IX e XI | Collects data, Online service | Clear and complete information on how personal data is collected, used, stored and protected, use policies that are public and clear, and consent for data processing highlighted from the other contract clauses. |
| Keep access logs for 6 months (`guarda-registros-6-meses`) | art. 15 | Online service | Access logs of the application (IP address, date and time of access) kept for six months, confidential, in a controlled and secure environment. It is an infrastructure duty, not visible text: check the hosting and the platform's log retention. |

Checked on: 2026-12-18.
<!-- END:norm-marco-civil -->

### Decreto 8.771/2016 (Marco Civil regulation)

<!-- BEGIN:norm-decreto-8771-2016 -->
<a id="norm-decreto-8771-2016"></a>

**Decreto 8.771/2016**: art. 13 sets security standards for providers that keep logs and personal data (strict access control, authentication, access inventory, encryption or equivalent) and art. 16 asks for those standards to be published, preferably on the website. Official text: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8771.htm>

| Requirement | Article | Applies to | What to have on the site |
|---|---|---|---|
| Security standards for logs, published (`padroes-seguranca-divulgados`) | arts. 13 e 16 | Online service | Strict access control, authentication, access inventory and encryption or equivalent for logs and personal data, and a clear description of those standards, preferably on the website, respecting business secrets. |

Checked on: 2026-12-18.
<!-- END:norm-decreto-8771-2016 -->

### Decreto 13.135/2026 (SAC)

<!-- BEGIN:norm-decreto-13135-2026 -->
<a id="norm-decreto-13135-2026"></a>

**Decreto 13.135/2026 (SAC)**: decree of 9 October 2026, published in the Diário Oficial da União on 13 October 2026 and in force 20 days after publication. Art. 24 revokes Decree 11,034/2022. It does not apply to every company: only to the suppliers in its art. 1, sole paragraph. Official text: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d13135.htm>

> **Caveat.** The decree does not list sectors. Whether a supplier is covered depends on the criteria set by its regulator (for example telecom, energy, health plans or aviation agencies) or on Central Bank supervision.

| Requirement | Article | Applies to | What to have on the site |
|---|---|---|---|
| SAC channels published on the site (`sac-divulgado-site`) | art. 9º, II | Federal SAC | The SAC channels and the information needed to use them, published clearly on the website, apps and other digital means used to advertise, offer, sell or provide the service. |
| 24/7 electronic channel with human service (`sac-canal-eletronico`) | arts. 10, 12 e 21 | Federal SAC | At least one electronic channel, widely publicized, working 24 hours a day, 7 days a week, with real-time human service from 8 a.m. to 8 p.m. every day, accessible to persons with disabilities, and non-urgent requests answered within seven calendar days. |

Checked on: 2026-12-18.
<!-- END:norm-decreto-13135-2026 -->

### Lei 12.527/2011 (Access to Information Law)

<!-- BEGIN:norm-lai -->
<a id="norm-lai"></a>

**Lei 12.527/2011 (LAI)**: art. 8 makes it mandatory for public bodies and entities to publish information on official websites and lists what those sites must have. Municipalities with up to 10,000 inhabitants are exempt from the online publication of § 2, except for real-time budget execution data. Official text: <https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm>

| Requirement | Article | Applies to | What to have on the site |
|---|---|---|---|
| Transparency on official websites (`lai-sitio-oficial`) | art. 8º, §§ 2º a 4º | Public sector | Content search tool, reports in several formats including open ones, machine-readable access, the formats used, authenticity and integrity, updated information, contact instructions and accessibility for persons with disabilities. |

Checked on: 2026-12-18.
<!-- END:norm-lai -->

### Decreto 5.296/2004 (accessibility in the public administration)

<!-- BEGIN:norm-decreto-5296-2004 -->
<a id="norm-decreto-5296-2004"></a>

**Decreto 5.296/2004**: art. 47 makes accessibility mandatory on portals and websites of the public administration and asks for the accessibility symbol on their entry pages. The 2004 text mentions only visual disability; the Inclusion Law (art. 63) is broader. Official text: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/decreto/d5296.htm>

| Requirement | Article | Applies to | What to have on the site |
|---|---|---|---|
| Accessible public portals with the symbol (`acessibilidade-administracao-publica`) | art. 47 | Public sector | Accessibility on portals and websites of the public administration and the accessibility symbol on the entry pages. |

Checked on: 2026-12-18.
<!-- END:norm-decreto-5296-2004 -->

## Evaluated and left out

Norms and topics that were researched but did not make the list, with
the reason.

<!-- BEGIN:excluded -->
| Norm or topic | Why it is not in the list |
|---|---|
| Decreto 11.034/2022 (SAC) | Revoked by Decree 13,135/2026 (art. 24), which is in the list. Guides that still cite Decree 11,034 are out of date. |
| PL 3.514/2015 (CDC e comércio eletrônico) | A bill, not a law. Its text is not in the consolidated Consumer Protection Code read on the check date. |
| CDC, art. 33 | Deals with sales by telephone and mail order and with paid telephone calls. It does not change what a website shows. |
| Lei 12.741/2012 (tributos ao consumidor) | The approximate tax amount goes on the tax document (invoice) or on a panel in the store, not on a page of the website. |
| Medida Provisória 1.393/2026 | Changes the fines of art. 57 of the Consumer Protection Code. It has no effect on what the site shows, and its status (converted into law or not) was not checked. |
| eMAG (Modelo de Acessibilidade em Governo Eletrônico) | Reference model for federal government sites. Its text and current version were not read in an official source on the check date. |
| Lei 14.129/2021 (Governo Digital) | The articles about public websites were not read in detail on the check date. Planned for a future version. |
| Leis estaduais e municipais | Several states and cities have their own consumer and accessibility rules. This list covers only federal norms. |
| Regras de setor (saúde, finanças, profissões regulamentadas) | Sector rules (health surveillance, Central Bank, professional councils) add requirements on top of these. Advertising rules of professional councils are in the sister repository publicidade-profissoes-regulamentadas. |
<!-- END:excluded -->

## FAQ

**Does every company website need a privacy policy?**
The LGPD does not use that name, but any site that processes personal
data (a contact form, a newsletter, analytics or advertising cookies)
must give easy access to the information in art. 9: purpose, duration,
controller and contact, sharing, responsibilities and rights. A privacy
notice page is the usual way to do it.

**Does a site that only shows services, with no online sales, need the
CNPJ in the footer?**
Decree 7,962/2013 requires it for sites used to offer or close consumer
contracts. A purely institutional site is not named in the decree, but
showing legal name, CNPJ and address costs little and removes doubt when
the site does take orders or quote requests.

**Is the cookie banner required by law?**
The LGPD requires a legal basis for each processing; for non-necessary
cookies that is usually consent. The ANPD guidance describes how a
banner should collect it. The guidance itself is not a law, so the
requirement comes from the LGPD and the banner is the practical way to
meet it.

**Does the accessibility rule apply to small companies?**
Art. 63 of the Brazilian Inclusion Law covers sites kept by companies
with headquarters or commercial representation in Brazil and has no cut
by company size in its text.

**Does the SAC decree apply to my company?**
Only if the company is a supplier regulated by the federal Executive
that meets its regulator's criteria, or offers financial, payment or
credit services through digital means under Central Bank supervision.
Most companies are not covered; they still owe customer service under
Decree 7,962/2013 when they sell online.

**Can I use this list with my clients?**
Yes, commercially too, as long as you credit the source (CC BY 4.0).

## Limitations

- This is not legal advice and does not replace reading the norm or
  asking a lawyer.
- Each norm was read in an official source on the check date. Laws and
  decrees change: the SAC decree was replaced in October 2026, the LGPD
  was amended in 2026 and the ANPD keeps publishing regulations.
- Federal norms only. State and city laws, sector rules (health
  surveillance, Central Bank, professional councils) and court decisions
  are not covered.
- The "What to have on the site" column is a practical reading of the
  article. Where the reading goes beyond the text, the row says so.
- The audience of Marco Civil art. 15 (online service) is this list's
  reading; the law does not mention login or members areas.
- Requirements with no effect on the website (tax documents, fines,
  internal processes) are out of scope.

## Method

1. The list of norms came from the federal rules that govern online
   sales, advertising, prices, personal data, accessibility, internet
   use, customer service and public transparency.
2. Each norm was read in the official text on planalto.gov.br or on the
   ANPD pages at gov.br, in the consolidated version when there is one.
   Blogs, law firm articles and agency guides were not used as the
   source of a requirement.
3. Only articles that change what a site shows or does were kept, each
   with the audience it applies to.
4. Anything that could not be confirmed in an official source was left
   out or written with a caveat, and is listed in
   [Evaluated and left out](#evaluated-and-left-out).

Last check: 2026-12-18.

## File formats

| File | What it holds |
|---|---|
| [`data/obrigacoes.json`](data/obrigacoes.json) | Single source of the list: audiences, norms, requirements and what was left out, in Portuguese, English and Spanish |
| [`data/obrigacoes.csv`](data/obrigacoes.csv) | One row per requirement, generated from the JSON, for spreadsheets and audits |
| [`data/normas.csv`](data/normas.csv) | One row per norm, with the official link |
| [`scripts/build.py`](scripts/build.py) | Validates the JSON (including that every norm link is on an official domain) and generates the CSVs and the tables of the three READMEs. Python standard library only |

To change the list, edit the JSON and run:

```
python scripts/build.py
```

GitHub Actions runs `python scripts/build.py --check` on every push and
pull request, and fails if the CSVs or the READMEs are out of date.

## Related repositories

Other open source repositories by the same author:

- [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas): advertising rules of Brazilian professional councils (OAB, CFM, CFO and more) for websites, SEO, reviews and ads, the sector layer on top of this list.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 verifiable checklists for building and running websites, each item linked to primary documentation.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): JSON-LD templates for Brazilian service businesses, useful to mark up the company identification this list asks for.

## Contributing

Corrections, norms that were published, amended or revoked, and
suggestions of requirements to add are welcome. See
[CONTRIBUTING.md](CONTRIBUTING.md) for the criteria and the format.

## Author

[Lucas Ferraz](https://lucasferraz.com) is an SEO, website development and Generative Engine Optimization specialist and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## License

The list content (tables, notes, CSV and JSON) is licensed under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/),
see [LICENSE](LICENSE). The script is under the MIT license, see
[LICENSE-CODE](LICENSE-CODE). The laws, decrees, resolutions and guides
cited are official texts of the Brazilian government.
