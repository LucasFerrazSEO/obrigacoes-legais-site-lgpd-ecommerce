[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# obrigacoes-legais-site-lgpd-ecommerce

[![Contenido: CC BY 4.0](https://img.shields.io/badge/Contenido-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/obrigacoes-legais-site-lgpd-ecommerce/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/obrigacoes-legais-site-lgpd-ecommerce/actions/workflows/validate.yml)

Lista curada de las **obligaciones legales del sitio web de una empresa
brasileña**: lo que la legislación federal de Brasil exige que el sitio
muestre o haga, del CNPJ en el pie de página al banner de cookies. Para
cada obligación trae la norma, el artículo, el enlace al texto oficial
(Planalto, ANPD, gov.br), a quién se aplica (todo sitio, quien vende en
línea, quien recoge datos personales, servicios en línea, proveedores
sujetos al SAC federal, sector público), qué exigir en el sitio y la
fecha de la verificación. Cubre el decreto de comercio electrónico
(Decreto 7.962/2013), el Código de Defensa del Consumidor, la ley de
exhibición de precios, la LGPD con las resoluciones y la guía de cookies
de la ANPD, la Ley Brasileña de Inclusión (art. 63), el Marco Civil de
Internet, el nuevo decreto del SAC (Decreto 13.135/2026) y la Ley de
Acceso a la Información.

Creado y mantenido por [Lucas Ferraz](https://lucasferraz.com), especialista en SEO y Generative Engine Optimization en Brasil, con contenido bajo CC BY 4.0 y código bajo la licencia MIT. Para citarlo, use **Cite this repository** en GitHub (`CITATION.cff`).

> **Esto no es asesoría jurídica.** Es un resumen de normas federales de
> Brasil, hecho para que quien crea o mantiene un sitio verifique que lo
> básico está. Lea la propia norma y, ante la duda, consulte a un
> abogado. Las reglas sectoriales, las leyes estatales y municipales y
> las decisiones judiciales no están cubiertas.

## Resumen rápido

| | |
|---|---|
| Qué es | Lista curada de las obligaciones legales que cambian lo que el sitio de una empresa brasileña muestra o hace, cada una con norma, artículo, enlace oficial y público |
| Para quién | Desarrolladores, profesionales de SEO, agencias, dueños de tiendas en línea y quien crea, audita o mantiene el sitio de una empresa en Brasil |
| Problema que resuelve | Saber, antes de que el sitio salga al aire o durante una auditoría, qué páginas, datos, botones y canales exige la ley federal y cuáles valen para ese sitio |
| Qué incluye | 14 normas y 39 obligaciones con artículo, público y qué exigir en el sitio en portugués, inglés y español, los enlaces oficiales, la lista de lo que quedó fuera con el motivo y el mismo contenido en CSV y JSON |
| Idioma del contenido | Portugués de Brasil, con versiones en inglés y español |
| Superficies relacionadas | Pie de página, aviso de privacidad, banner de cookies, checkout, páginas de producto, páginas de contacto y de atención, página de accesibilidad |
| Limitaciones | Las normas cambian y los tribunales las interpretan. Solo normas federales. No es asesoría jurídica. Vea [Limitaciones](#limitaciones) |
| Licencia | Contenido CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com), agencia de SEO y GEO con sede en Belo Horizonte, Brasil, que atiende a empresas de todo Brasil y a brasileños con empresa en cualquier país |
| Cómo citar | `Cite this repository` (`CITATION.cff`), ids estables como `arrependimento-7-dias` o `encarregado-divulgado` |

## Contenido

- [Resumen rápido](#resumen-rápido)
- [Obligaciones por público](#obligaciones-por-público)
- [A quién cubre cada columna](#a-quién-cubre-cada-columna)
- [Normas verificadas](#normas-verificadas)
- [Por dónde empezar](#por-dónde-empezar)
- [Obligaciones por norma](#obligaciones-por-norma)
- [Evaluado y dejado fuera](#evaluado-y-dejado-fuera)
- [Preguntas frecuentes](#preguntas-frecuentes)
- [Limitaciones](#limitaciones)
- [Método](#método)
- [Formatos de archivo](#formatos-de-archivo)
- [Repositorios relacionados](#repositorios-relacionados)
- [Cómo contribuir](#cómo-contribuir)
- [Autor](#autor)
- [Licencia](#licencia)

## Obligaciones por público

La marca indica que la obligación vale para ese tipo de sitio. Cada fila
lleva a la sección de su norma.

<!-- BEGIN:matrix -->
| Obligación | Todo sitio | Vende en línea | Recoge datos | Servicio en línea | SAC federal | Sector público |
|---|---|---|---|---|---|---|
| [Razón social y CNPJ](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 2º, I) |  | ✓ |  |  |  |  |
| [Dirección física y electrónica](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 2º, II) |  | ✓ |  |  |  |  |
| [Características esenciales y riesgos](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 2º, III) |  | ✓ |  |  |  |  |
| [Gastos adicionales en el precio](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 2º, IV) |  | ✓ |  |  |  |  |
| [Condiciones y restricciones de la oferta](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 2º, V e VI) |  | ✓ |  |  |  |  |
| [Compras colectivas](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 3º) |  | ✓ |  |  |  |  |
| [Resumen y copia del contrato](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 4º, I e IV) |  | ✓ |  |  |  |  |
| [Corrección de errores y confirmación del pedido](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 4º, II e III) |  | ✓ |  |  |  |  |
| [Atención electrónica en 5 días](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 4º, V e VI, parágrafo único) |  | ✓ |  |  |  |  |
| [Seguridad en el pago y en los datos](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 4º, VII) |  | ✓ |  |  |  |  |
| [Cómo ejercer el desistimiento](#norm-decreto-7962-2013) (Decreto 7.962/2013, art. 5º) |  | ✓ |  |  |  |  |
| [La oferta del sitio obliga a la empresa](#norm-cdc) (Lei 8.078/1990 (CDC), arts. 30 e 35) | ✓ |  |  |  |  |  |
| [Información de la oferta en portugués](#norm-cdc) (Lei 8.078/1990 (CDC), art. 31) |  | ✓ |  |  |  |  |
| [Sin publicidad engañosa o abusiva](#norm-cdc) (Lei 8.078/1990 (CDC), arts. 36 e 37) | ✓ |  |  |  |  |  |
| [Desistimiento en 7 días](#norm-cdc) (Lei 8.078/1990 (CDC), art. 49) |  | ✓ |  |  |  |  |
| [Oferta de crédito y venta a plazos](#norm-cdc) (Lei 8.078/1990 (CDC), art. 54-B) |  | ✓ |  |  |  |  |
| [Precio al contado junto al producto, fuente de al menos doce](#norm-lei-10962-2004) (Lei 10.962/2004, art. 2º, III) |  | ✓ |  |  |  |  |
| [Descuento por plazo o medio de pago](#norm-lei-10962-2004) (Lei 10.962/2004, art. 5º-A) |  | ✓ |  |  |  |  |
| [Precio legible y condiciones completas de pago a plazos](#norm-decreto-5903-2006) (Decreto 5.903/2006, arts. 2º, 3º, 9º e 10, parágrafo único) |  | ✓ |  |  |  |  |
| [Aviso o política de privacidad](#norm-lgpd) (Lei 13.709/2018 (LGPD), arts. 6º, VI e 9º) |  |  | ✓ |  |  |  |
| [Base legal y consentimiento](#norm-lgpd) (Lei 13.709/2018 (LGPD), arts. 7º e 8º) |  |  | ✓ |  |  |  |
| [Solicitud de derechos del titular](#norm-lgpd) (Lei 13.709/2018 (LGPD), art. 18) |  |  | ✓ |  |  |  |
| [Encargado divulgado](#norm-lgpd) (Lei 13.709/2018 (LGPD), art. 41, § 1º) |  |  | ✓ |  |  |  |
| [Datos de niños](#norm-lgpd) (Lei 13.709/2018 (LGPD), art. 14) |  |  | ✓ |  |  |  |
| [Seguridad de los datos personales](#norm-lgpd) (Lei 13.709/2018 (LGPD), art. 46) |  |  | ✓ |  |  |  |
| [Canal del titular en la pequeña empresa](#norm-anpd-res-2-2022) (Resolução CD/ANPD 2/2022, art. 11) |  |  | ✓ |  |  |  |
| [Dónde y cómo divulgar al encargado](#norm-anpd-res-18-2024) (Resolução CD/ANPD 18/2024, arts. 8º e 9º) |  |  | ✓ |  |  |  |
| [Banner de cookies con botón de rechazar](#norm-anpd-guia-cookies) (Guia de cookies da ANPD (2022), seção Banners de cookies) |  |  | ✓ |  |  |  |
| [Cookies por consentimiento desactivadas por defecto](#norm-anpd-guia-cookies) (Guia de cookies da ANPD (2022), seção Banners de cookies) |  |  | ✓ |  |  |  |
| [Política de cookies](#norm-anpd-guia-cookies) (Guia de cookies da ANPD (2022), seção Política de cookies) |  |  | ✓ |  |  |  |
| [Sitio accesible](#norm-lbi) (Lei 13.146/2015 (LBI), art. 63, caput) | ✓ |  |  |  |  | ✓ |
| [Símbolo de accesibilidad](#norm-lbi) (Lei 13.146/2015 (LBI), art. 63, § 1º) | ✓ |  |  |  |  | ✓ |
| [Términos claros y consentimiento destacado](#norm-marco-civil) (Lei 12.965/2014 (Marco Civil da Internet), art. 7º, VIII, IX e XI) |  |  | ✓ | ✓ |  |  |
| [Guarda de registros de acceso por 6 meses](#norm-marco-civil) (Lei 12.965/2014 (Marco Civil da Internet), art. 15) |  |  |  | ✓ |  |  |
| [Estándares de seguridad de los registros divulgados](#norm-decreto-8771-2016) (Decreto 8.771/2016, arts. 13 e 16) |  |  |  | ✓ |  |  |
| [Canales del SAC divulgados en el sitio](#norm-decreto-13135-2026) (Decreto 13.135/2026 (SAC), art. 9º, II) |  |  |  |  | ✓ |  |
| [Canal electrónico 24 h con atención humana](#norm-decreto-13135-2026) (Decreto 13.135/2026 (SAC), arts. 10, 12 e 21) |  |  |  |  | ✓ |  |
| [Transparencia en el sitio oficial](#norm-lai) (Lei 12.527/2011 (LAI), art. 8º, §§ 2º a 4º) |  |  |  |  |  | ✓ |
| [Portal público accesible con el símbolo](#norm-decreto-5296-2004) (Decreto 5.296/2004, art. 47) |  |  |  |  |  | ✓ |
<!-- END:matrix -->

## A quién cubre cada columna

<!-- BEGIN:audiences -->
- **Todo sitio** (`all_sites`): cualquier sitio mantenido por una empresa con sede o representación comercial en Brasil.
- **Vende en línea** (`consumer_sales`): tiendas en línea y cualquier sitio usado para ofrecer o cerrar un contrato de consumo (producto o servicio) por medios electrónicos.
- **Recoge datos** (`personal_data`): sitios que tratan datos personales: formulario de contacto o presupuesto, boletín, registro, cookies de análisis o de publicidad, chat.
- **Servicio en línea** (`online_service`): empresas que mantienen una aplicación de internet de forma organizada, profesional y con fines económicos (Marco Civil, art. 15). Lectura de esta lista: sitios con cuenta, inicio de sesión, área de miembros o servicio usado en línea.
- **SAC federal** (`regulated_sac`): proveedores regulados por el Poder Ejecutivo federal que cumplen los criterios de su regulador y proveedores de servicios financieros, de pago o de crédito por medios digitales bajo regulación o supervisión del Banco Central (Decreto 13.135/2026).
- **Sector público** (`public_sector`): sitios de órganos y entidades públicas.
<!-- END:audiences -->

Un sitio puede estar en varias columnas a la vez. Un sitio de empresa
con formulario de presupuesto y cookies de análisis está en "Todo sitio"
y "Recoge datos"; una tienda en línea suele estar en "Todo sitio",
"Vende en línea" y "Recoge datos".

## Normas verificadas

<!-- BEGIN:norms -->
| Norma | Tipo | Qué cubre | Verificado el |
|---|---|---|---|
| [Decreto 7.962/2013](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm) | Decreto | Decreto del comercio electrónico: identificación, oferta, atención facilitada y desistimiento | 2026-12-18 |
| [Lei 8.078/1990 (CDC)](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Ley | Código de Defensa del Consumidor: oferta, publicidad, desistimiento y crédito | 2026-12-18 |
| [Lei 10.962/2004](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l10.962.htm) | Ley | Ley de exhibición de precios, con la regla del comercio electrónico incluida por la Ley 13.543/2017 | 2026-12-18 |
| [Decreto 5.903/2006](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/decreto/d5903.htm) | Decreto | Reglamento de la ley de precios, extendido al comercio electrónico | 2026-12-18 |
| [Lei 13.709/2018 (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm) | Ley | Ley General de Protección de Datos Personales de Brasil | 2026-12-18 |
| [Resolução CD/ANPD 2/2022](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022) | Resolución de la ANPD | Reglas de la LGPD para agentes de tratamiento de pequeño porte (micro y pequeñas empresas, MEI y startups) | 2026-12-18 |
| [Resolução CD/ANPD 18/2024](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd) | Resolución de la ANPD | Reglamento sobre la actuación del encargado del tratamiento de datos personales | 2026-12-18 |
| [Guia de cookies da ANPD (2022)](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-orientativo-cookies-e-protecao-de-dados-pessoais.pdf) | Guía (orientación) | Guía orientativa de la ANPD sobre cookies y protección de datos personales | 2026-12-18 |
| [Lei 13.146/2015 (LBI)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13146.htm) | Ley | Ley Brasileña de Inclusión de la Persona con Discapacidad | 2026-12-18 |
| [Lei 12.965/2014 (Marco Civil da Internet)](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm) | Ley | Marco Civil de Internet de Brasil | 2026-12-18 |
| [Decreto 8.771/2016](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8771.htm) | Decreto | Reglamento del Marco Civil: estándares de seguridad de registros y datos personales | 2026-12-18 |
| [Decreto 13.135/2026 (SAC)](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d13135.htm) | Decreto | Reglas del Servicio de Atención al Consumidor (SAC), en lugar del Decreto 11.034/2022 | 2026-12-18 |
| [Lei 12.527/2011 (LAI)](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm) | Ley | Ley de Acceso a la Información | 2026-12-18 |
| [Decreto 5.296/2004](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/decreto/d5296.htm) | Decreto | Decreto de accesibilidad: portales y sitios de la administración pública | 2026-12-18 |
<!-- END:norms -->

## Por dónde empezar

1. Encuentre las columnas que describen el sitio en
   [la tabla](#obligaciones-por-público). La mayoría de los sitios de
   empresa está al menos en "Todo sitio" y "Recoge datos".
2. Ponga la identificación de la empresa en el pie de todas las páginas:
   razón social, CNPJ, dirección física y un canal de contacto. Para
   quien vende en línea es exigencia del Decreto 7.962/2013, art. 2;
   para cualquier empresa también ayuda a buscadores y sistemas de IA a
   vincular el sitio con la empresa correcta.
3. Escriba el aviso de privacidad con los puntos del art. 9 de la LGPD y
   divulgue al encargado, o el canal de contacto de la pequeña empresa.
4. Revise el banner de cookies según la guía de la ANPD: botón de
   rechazar tan visible como el de aceptar y cookies basadas en
   consentimiento desactivadas por defecto.
5. Si el sitio vende: revise la página de producto (precio, gastos
   adicionales, pago a plazos), el checkout (corrección de errores,
   confirmación, contrato) y la página de cambios (desistimiento en 7
   días y cómo ejercerlo).
6. Pruebe la accesibilidad y ponga el símbolo de accesibilidad en un
   lugar destacado.
7. Anote la fecha en que verificó cada norma. El decreto del SAC, por
   ejemplo, cambió en octubre de 2026.

## Obligaciones por norma

### Decreto 7.962/2013 (comercio electrónico)

<!-- BEGIN:norm-decreto-7962-2013 -->
<a id="norm-decreto-7962-2013"></a>

**Decreto 7.962/2013**: reglamenta el Código de Defensa del Consumidor en la contratación por comercio electrónico. El art. 2 vale para sitios u otros medios electrónicos usados para ofrecer o cerrar un contrato de consumo, lo que incluye tiendas en línea y también servicios vendidos en línea. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm>

| Obligación | Artículo | A quién se aplica | Qué exigir en el sitio |
|---|---|---|---|
| Razón social y CNPJ (`identificacao-cnpj`) | art. 2º, I | Vende en línea | Razón social y CNPJ (o CPF, si el vendedor es persona física) en un lugar destacado y de fácil visualización, en general en el pie de todas las páginas. |
| Dirección física y electrónica (`endereco-contato`) | art. 2º, II | Vende en línea | Dirección física, correo electrónico y demás datos para localizar y contactar a la empresa, en el mismo lugar destacado. |
| Características esenciales y riesgos (`caracteristicas-produto`) | art. 2º, III | Vende en línea | Características esenciales del producto o servicio en su página, incluidos los riesgos para la salud y la seguridad. |
| Gastos adicionales en el precio (`preco-despesas`) | art. 2º, IV | Vende en línea | Precio con el detalle de los gastos adicionales o accesorios, como envío y seguro, antes de cerrar la compra. |
| Condiciones y restricciones de la oferta (`condicoes-oferta`) | art. 2º, V e VI | Vende en línea | Formas de pago, disponibilidad, forma y plazo de la entrega o de la ejecución del servicio y cualquier restricción a la oferta, de forma clara y ostensible. |
| Compras colectivas (`compra-coletiva`) | art. 3º | Vende en línea | En compras colectivas o modalidades análogas, también la cantidad mínima de consumidores, el plazo para usar la oferta y la identificación del responsable del sitio y del proveedor del producto o servicio. |
| Resumen y copia del contrato (`resumo-contrato`) | art. 4º, I e IV | Vende en línea | Un resumen del contrato antes de la contratación, con énfasis en las cláusulas que limitan derechos, y el contrato disponible justo después de la compra en un medio que permita conservarlo y reproducirlo. |
| Corrección de errores y confirmación del pedido (`corrigir-erros-confirmar`) | art. 4º, II e III | Vende en línea | Herramientas para detectar y corregir errores antes de terminar la contratación (revisión del carrito, campos editables) y confirmación inmediata de la recepción del pedido. |
| Atención electrónica en 5 días (`atendimento-eletronico`) | art. 4º, V e VI, parágrafo único | Vende en línea | Un canal de atención electrónico para información, dudas, reclamos, suspensión o cancelación, con confirmación inmediata de cada solicitud por el mismo medio y respuesta en hasta cinco días. |
| Seguridad en el pago y en los datos (`seguranca-pagamento`) | art. 4º, VII | Vende en línea | Mecanismos de seguridad eficaces para el pago y para el tratamiento de los datos del consumidor. En la práctica: HTTPS en todas las páginas y un medio de pago que no exponga datos de tarjeta. *Salvedad.* HTTPS y el medio de pago son lectura de esta lista sobre el artículo. |
| Cómo ejercer el desistimiento (`arrependimento-meios`) | art. 5º | Vende en línea | Información clara y ostensible sobre cómo desistir; desistimiento posible por la misma herramienta usada en la compra; confirmación inmediata de la solicitud; y aviso a la entidad financiera o emisora de la tarjeta para que no se cobre o se reembolse. |

Verificado el: 2026-12-18.
<!-- END:norm-decreto-7962-2013 -->

### Lei 8.078/1990 (Código de Defensa del Consumidor)

<!-- BEGIN:norm-cdc -->
<a id="norm-cdc"></a>

**Lei 8.078/1990 (CDC)**: ley general del consumidor. Los artículos de abajo son los que cambian lo que muestra el sitio: información de la oferta, oferta vinculante, publicidad engañosa, desistimiento de 7 días en la compra fuera del establecimiento y la información exigida en la oferta de crédito o de venta a plazos. Texto oficial: <https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm>

> **Salvedad.** El art. 49 no menciona internet. Vale para la contratación fuera del establecimiento comercial, y el Decreto 7.962/2013 (art. 5) define cómo se ejerce el derecho en línea. El proyecto que incluiría un capítulo de comercio electrónico en el Código (PL 3.514/2015) no consta en el texto consolidado leído en la fecha de la verificación.

| Obligación | Artículo | A quién se aplica | Qué exigir en el sitio |
|---|---|---|---|
| La oferta del sitio obliga a la empresa (`oferta-vincula`) | arts. 30 e 35 | Todo sitio | Toda información o publicidad suficientemente precisa en el sitio integra el contrato. Mantener precios, plazos y condiciones actualizados y retirar las ofertas vencidas. |
| Información de la oferta en portugués (`informacao-portugues`) | art. 31 | Vende en línea | Información correcta, clara, precisa, ostensible y en portugués sobre características, cantidad, composición, precio, garantía, validez, origen y riesgos. |
| Sin publicidad engañosa o abusiva (`publicidade-enganosa`) | arts. 36 e 37 | Todo sitio | Ninguna afirmación falsa o que induzca a error por omitir un dato esencial. Guardar los datos que respaldan cada afirmación (cifras, premios, comparaciones), porque el anunciante debe poder presentarlos. |
| Desistimiento en 7 días (`arrependimento-7-dias`) | art. 49 | Vende en línea | Página o sección de cambios y devoluciones que diga que el consumidor puede desistir en 7 días desde la firma o la recepción del producto o servicio, con devolución inmediata de lo pagado, actualizado. |
| Oferta de crédito y venta a plazos (`oferta-credito`) | art. 54-B | Vende en línea | Cuando el sitio ofrece crédito o venta a plazos: costo efectivo total, tasa mensual de interés y cargos por mora, monto y número de cuotas, validez de la oferta (mínimo de dos días), nombre y dirección del proveedor, incluida la electrónica, y el derecho al pago anticipado. |

Verificado el: 2026-12-18.
<!-- END:norm-cdc -->

### Lei 10.962/2004 (exhibición de precios)

<!-- BEGIN:norm-lei-10962-2004 -->
<a id="norm-lei-10962-2004"></a>

**Lei 10.962/2004**: define cómo se informa el precio al consumidor en el comercio minorista. El art. 2, III trata del comercio electrónico y el art. 5-A de los descuentos por plazo o medio de pago. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l10.962.htm>

> **Salvedad.** La ley dice que la fuente no puede ser inferior a doce y no indica la unidad. Tampoco dice si una empresa que no publica precios (servicio por presupuesto) está obligada a publicarlos.

| Obligación | Artículo | A quién se aplica | Qué exigir en el sitio |
|---|---|---|---|
| Precio al contado junto al producto, fuente de al menos doce (`preco-a-vista-fonte-12`) | art. 2º, III | Vende en línea | Precio al contado mostrado de forma ostensible junto a la imagen del producto o la descripción del servicio, en caracteres fácilmente legibles, con fuente no inferior a doce. |
| Descuento por plazo o medio de pago (`desconto-pagamento`) | art. 5º-A | Vende en línea | Cualquier descuento según el plazo o el medio de pago (por ejemplo, Pix o al contado) informado en un lugar y formato visibles. |

Verificado el: 2026-12-18.
<!-- END:norm-lei-10962-2004 -->

### Decreto 5.903/2006 (reglamento de la ley de precios)

<!-- BEGIN:norm-decreto-5903-2006 -->
<a id="norm-decreto-5903-2006"></a>

**Decreto 5.903/2006**: el art. 10, párrafo único (incluido por el Decreto 7.962/2013) hace que los arts. 2, 3 y 9 valgan en el comercio electrónico: información de precio clara y legible, precio al contado con las condiciones de un eventual pago a plazos y la lista de prácticas que cuentan como infracción. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/decreto/d5903.htm>

| Obligación | Artículo | A quién se aplica | Qué exigir en el sitio |
|---|---|---|---|
| Precio legible y condiciones completas de pago a plazos (`preco-parcelado-legivel`) | arts. 2º, 3º, 9º e 10, parágrafo único | Vende en línea | Precio total al contado; en el pago a plazos, monto total financiado, número, periodicidad y valor de las cuotas e intereses. Nada de fuente, color o contraste que dificulte leer el precio. |

Verificado el: 2026-12-18.
<!-- END:norm-decreto-5903-2006 -->

### Lei 13.709/2018 (LGPD)

<!-- BEGIN:norm-lgpd -->
<a id="norm-lgpd"></a>

**Lei 13.709/2018 (LGPD)**: vale para quien trata datos personales, también a través del sitio. La ley no usa la expresión política de privacidad, pero el art. 9 exige la información que esa página suele reunir, con acceso facilitado, de forma clara, adecuada y ostensiva. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm>

> **Salvedad.** La Ley 15.352/2026 dio nueva redacción a la definición de encargado (encarregado) en el art. 5, VIII. El deber de divulgar la identidad y el contacto del encargado (art. 41) sigue igual en el texto consolidado.

| Obligación | Artículo | A quién se aplica | Qué exigir en el sitio |
|---|---|---|---|
| Aviso o política de privacidad (`aviso-privacidade`) | arts. 6º, VI e 9º | Recoge datos | Página de fácil acceso con la finalidad de cada tratamiento, forma y duración, identificación y contacto del responsable, uso compartido y su finalidad, responsabilidades de los agentes y los derechos del titular del art. 18. |
| Base legal y consentimiento (`base-legal-consentimento`) | arts. 7º e 8º | Recoge datos | Cada tratamiento en el sitio necesita una base legal. Cuando es el consentimiento: finalidad determinada (la autorización genérica es nula), manifestación clara del usuario, cláusula destacada si es por escrito y revocación gratuita y facilitada. |
| Solicitud de derechos del titular (`direitos-titular`) | art. 18 | Recoge datos | Un medio para que el titular pida confirmación, acceso, corrección, eliminación, portabilidad, información sobre el uso compartido y revocación del consentimiento, sin costo. |
| Encargado divulgado (`encarregado-divulgado`) | art. 41, § 1º | Recoge datos | Identidad y contacto del encargado divulgados de forma clara y objetiva, preferentemente en el sitio del responsable. |
| Datos de niños (`dados-criancas`) | art. 14 | Recoge datos | Si el sitio recoge datos de niños: consentimiento específico y destacado de uno de los padres o responsable, e información pública sobre los datos recogidos, el uso y cómo ejercer los derechos, en lenguaje simple. |
| Seguridad de los datos personales (`seguranca-dados`) | art. 46 | Recoge datos | Medidas técnicas y administrativas que protejan los datos de accesos no autorizados y de pérdidas accidentales o ilícitas: HTTPS, plataforma y plugins actualizados, acceso restringido a los envíos de formularios y a las copias de seguridad. *Salvedad.* Los ejemplos son lectura de esta lista. La ley no enumera medidas específicas. |

Verificado el: 2026-12-18.
<!-- END:norm-lgpd -->

### Resolução CD/ANPD 2/2022 (agentes de pequeño porte)

<!-- BEGIN:norm-anpd-res-2-2022 -->
<a id="norm-anpd-res-2-2022"></a>

**Resolução CD/ANPD 2/2022**: flexibiliza deberes de la LGPD para agentes de pequeño porte. El art. 11 los exime de designar encargado, siempre que haya un canal de comunicación con el titular. El art. 3 enumera quién no se beneficia, como el tratamiento de alto riesgo y los ingresos por encima del límite de la pequeña empresa. Texto oficial: <https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022>

> **Salvedad.** La ANPD indica que esta resolución está vigente con cambios de la Resolución CD/ANPD 15/2024. Lea el texto actualizado en la página de la ANPD antes de apoyarse en cualquier artículo.

| Obligación | Artículo | A quién se aplica | Qué exigir en el sitio |
|---|---|---|---|
| Canal del titular en la pequeña empresa (`canal-pequeno-porte`) | art. 11 | Recoge datos | El agente de pequeño porte que no designe encargado debe ofrecer un canal de comunicación con el titular (un correo o formulario en el aviso de privacidad sirve). Designar encargado cuenta como buena práctica. |

Verificado el: 2026-12-18.
<!-- END:norm-anpd-res-2-2022 -->

### Resolução CD/ANPD 18/2024 (encargado)

<!-- BEGIN:norm-anpd-res-18-2024 -->
<a id="norm-anpd-res-18-2024"></a>

**Resolução CD/ANPD 18/2024**: publicada el 16/07/2024 e indicada como vigente por la ANPD. Los arts. 8 y 9 dicen cómo y dónde se divulgan la identidad y el contacto del encargado en el sitio. Texto oficial: <https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd>

> **Salvedad.** El enlace lleva a la lista de reglamentaciones de la ANPD, que apunta al texto publicado en el Diário Oficial da União.

| Obligación | Artículo | A quién se aplica | Qué exigir en el sitio |
|---|---|---|---|
| Dónde y cómo divulgar al encargado (`encarregado-destaque`) | arts. 8º e 9º | Recoge datos | Identidad y contacto del encargado actualizados, en un lugar destacado y de fácil acceso en el sitio: nombre completo (o razón social y nombre completo del responsable) y un medio de contacto que permita al titular ejercer sus derechos y a la ANPD comunicarse con la empresa. |

Verificado el: 2026-12-18.
<!-- END:norm-anpd-res-18-2024 -->

### Guía de cookies de la ANPD (2022)

<!-- BEGIN:norm-anpd-guia-cookies -->
<a id="norm-anpd-guia-cookies"></a>

**Guia de cookies da ANPD (2022)**: versión 1.0, octubre de 2022. Es una guía con buenas prácticas no exhaustivas y no una ley: lo que obliga es la LGPD. Es la referencia oficial para el banner de cookies en Brasil. Texto oficial: <https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-orientativo-cookies-e-protecao-de-dados-pessoais.pdf>

| Obligación | Artículo | A quién se aplica | Qué exigir en el sitio |
|---|---|---|---|
| Banner de cookies con botón de rechazar (`banner-cookies-rejeitar`) | seção Banners de cookies | Recoge datos | Banner con un botón fácil de ver para rechazar todas las cookies no necesarias, en el primer y en el segundo nivel, y un enlace para gestionar preferencias y ejercer derechos. Evitar un único botón de aceptar y un mayor destaque solo para aceptar. |
| Cookies por consentimiento desactivadas por defecto (`cookies-desativados-padrao`) | seção Banners de cookies | Recoge datos | Cookies clasificadas por categoría, con la finalidad de cada una, consentimiento por finalidad y cookies basadas en consentimiento desactivadas por defecto. Las cookies estrictamente necesarias no requieren consentimiento. |
| Política de cookies (`politica-cookies`) | seção Política de cookies | Recoge datos | Información sobre cookies en portugués, con un medio para revocar el consentimiento. Puede ser una sección del aviso de privacidad, una página aparte o el propio banner: la página aparte es una de las opciones, no una exigencia. |

Verificado el: 2026-12-18.
<!-- END:norm-anpd-guia-cookies -->

### Lei 13.146/2015 (Ley Brasileña de Inclusión)

<!-- BEGIN:norm-lbi -->
<a id="norm-lbi"></a>

**Lei 13.146/2015 (LBI)**: el art. 63 hace obligatoria la accesibilidad en los sitios mantenidos por empresas con sede o representación comercial en Brasil y por órganos de gobierno, sin corte por tamaño en el texto. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13146.htm>

> **Salvedad.** La ley habla de las mejores prácticas y directrices de accesibilidad adoptadas internacionalmente y no menciona las WCAG. Leer las WCAG como esa referencia es práctica habitual, no texto de la ley. No se encontró reglamento específico del art. 63.

| Obligación | Artículo | A quién se aplica | Qué exigir en el sitio |
|---|---|---|---|
| Sitio accesible (`acessibilidade-site`) | art. 63, caput | Todo sitio, Sector público | Información del sitio accesible para personas con discapacidad, según las mejores prácticas y directrices adoptadas internacionalmente: texto alternativo en imágenes, navegación por teclado, contraste, formularios etiquetados y subtítulos en videos. *Salvedad.* La lista de prácticas es lectura de esta lista sobre las directrices internacionales (WCAG). |
| Símbolo de accesibilidad (`simbolo-acessibilidade`) | art. 63, § 1º | Todo sitio, Sector público | Símbolo de accesibilidad destacado, en general en el encabezado o en el pie, con enlace a una página que describa los recursos de accesibilidad del sitio. *Salvedad.* La ley pide solo el símbolo destacado. La posición y la página del enlace son lectura de esta lista. |

Verificado el: 2026-12-18. Más información (en portugués de Brasil): <https://lucasferrazseo.com/blog/sites-para-empresas/acessibilidade-em-sites/>
<!-- END:norm-lbi -->

### Lei 12.965/2014 (Marco Civil de Internet)

<!-- BEGIN:norm-marco-civil -->
<a id="norm-marco-civil"></a>

**Lei 12.965/2014 (Marco Civil da Internet)**: define los derechos del usuario (art. 7) y el deber del proveedor de aplicaciones de guardar los registros de acceso (art. 15). Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm>

> **Salvedad.** El art. 15 no habla de inicio de sesión ni de área de miembros. El criterio es la persona jurídica que ejerce la actividad de proveedor de aplicaciones de forma organizada, profesional y con fines económicos. Si un sitio institucional simple encaja es cuestión de interpretación; el público usado aquí es lectura de esta lista.

| Obligación | Artículo | A quién se aplica | Qué exigir en el sitio |
|---|---|---|---|
| Términos claros y consentimiento destacado (`informacao-coleta-dados`) | art. 7º, VIII, IX e XI | Recoge datos, Servicio en línea | Información clara y completa sobre la recogida, el uso, el almacenamiento y la protección de los datos personales, políticas de uso públicas y claras y consentimiento sobre el tratamiento de datos destacado de las demás cláusulas. |
| Guarda de registros de acceso por 6 meses (`guarda-registros-6-meses`) | art. 15 | Servicio en línea | Registros de acceso a la aplicación (IP, fecha y hora) guardados durante seis meses, en secreto, en un entorno controlado y seguro. Es una obligación de infraestructura, no un texto visible: revisar la retención de registros del alojamiento y de la plataforma. |

Verificado el: 2026-12-18.
<!-- END:norm-marco-civil -->

### Decreto 8.771/2016 (reglamento del Marco Civil)

<!-- BEGIN:norm-decreto-8771-2016 -->
<a id="norm-decreto-8771-2016"></a>

**Decreto 8.771/2016**: el art. 13 define estándares de seguridad para el proveedor que guarda registros y datos personales (control estricto de acceso, autenticación, inventario de accesos, cifrado o equivalente) y el art. 16 pide divulgar esos estándares, preferentemente en el sitio. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8771.htm>

| Obligación | Artículo | A quién se aplica | Qué exigir en el sitio |
|---|---|---|---|
| Estándares de seguridad de los registros divulgados (`padroes-seguranca-divulgados`) | arts. 13 e 16 | Servicio en línea | Control estricto de acceso, autenticación, inventario de accesos y cifrado o equivalente para registros y datos personales, y una descripción clara de esos estándares, preferentemente en el sitio, respetando el secreto empresarial. |

Verificado el: 2026-12-18.
<!-- END:norm-decreto-8771-2016 -->

### Decreto 13.135/2026 (SAC)

<!-- BEGIN:norm-decreto-13135-2026 -->
<a id="norm-decreto-13135-2026"></a>

**Decreto 13.135/2026 (SAC)**: decreto del 9/10/2026, publicado en el Diário Oficial da União del 13/10/2026 y vigente veinte días después de la publicación. El art. 24 deroga el Decreto 11.034/2022. No vale para toda empresa: solo para los proveedores del art. 1, párrafo único. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d13135.htm>

> **Salvedad.** El decreto no enumera sectores. Si un proveedor está sujeto depende de los criterios de su regulador (por ejemplo, las agencias de telecomunicaciones, energía, salud suplementaria o aviación) o de la supervisión del Banco Central.

| Obligación | Artículo | A quién se aplica | Qué exigir en el sitio |
|---|---|---|---|
| Canales del SAC divulgados en el sitio (`sac-divulgado-site`) | art. 9º, II | SAC federal | Los canales del SAC y la información para usarlos divulgados de forma clara en el sitio, en las aplicaciones y en los demás medios digitales usados para divulgar, ofrecer, contratar o prestar el servicio. |
| Canal electrónico 24 h con atención humana (`sac-canal-eletronico`) | arts. 10, 12 e 21 | SAC federal | Al menos un canal electrónico ampliamente divulgado, que funcione 24 horas al día, siete días a la semana, con atención en tiempo real por una persona de 8 a 20 h todos los días, accesible para personas con discapacidad, y solicitudes no urgentes respondidas en hasta siete días corridos. |

Verificado el: 2026-12-18.
<!-- END:norm-decreto-13135-2026 -->

### Lei 12.527/2011 (Ley de Acceso a la Información)

<!-- BEGIN:norm-lai -->
<a id="norm-lai"></a>

**Lei 12.527/2011 (LAI)**: el art. 8 obliga a los órganos y entidades públicas a divulgar información en sitios oficiales y enumera lo que esos sitios deben tener. Los municipios con hasta 10.000 habitantes quedan eximidos de la divulgación en internet del § 2, salvo la divulgación en tiempo real de la ejecución presupuestaria y financiera. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm>

| Obligación | Artículo | A quién se aplica | Qué exigir en el sitio |
|---|---|---|---|
| Transparencia en el sitio oficial (`lai-sitio-oficial`) | art. 8º, §§ 2º a 4º | Sector público | Herramienta de búsqueda de contenido, informes en varios formatos, incluidos los abiertos, acceso automatizado legible por máquina, indicación de los formatos usados, autenticidad e integridad, información actualizada, instrucciones de contacto y accesibilidad para personas con discapacidad. |

Verificado el: 2026-12-18.
<!-- END:norm-lai -->

### Decreto 5.296/2004 (accesibilidad en la administración pública)

<!-- BEGIN:norm-decreto-5296-2004 -->
<a id="norm-decreto-5296-2004"></a>

**Decreto 5.296/2004**: el art. 47 hace obligatoria la accesibilidad en los portales y sitios de la administración pública y pide el símbolo de accesibilidad en las páginas de entrada. El texto de 2004 menciona solo la discapacidad visual; la LBI (art. 63) es más amplia. Texto oficial: <https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/decreto/d5296.htm>

| Obligación | Artículo | A quién se aplica | Qué exigir en el sitio |
|---|---|---|---|
| Portal público accesible con el símbolo (`acessibilidade-administracao-publica`) | art. 47 | Sector público | Accesibilidad en los portales y sitios de la administración pública y símbolo de accesibilidad en las páginas de entrada. |

Verificado el: 2026-12-18.
<!-- END:norm-decreto-5296-2004 -->

## Evaluado y dejado fuera

Normas y temas investigados que no entraron en la lista, con el motivo.

<!-- BEGIN:excluded -->
| Norma o tema | Por qué quedó fuera |
|---|---|
| Decreto 11.034/2022 (SAC) | Derogado por el Decreto 13.135/2026 (art. 24), que está en la lista. Las guías que todavía citan el Decreto 11.034 están desactualizadas. |
| PL 3.514/2015 (CDC e comércio eletrônico) | Es un proyecto de ley, no una ley. El texto no consta en el Código consolidado leído en la fecha de la verificación. |
| CDC, art. 33 | Trata de la oferta por teléfono y por correo y de las llamadas telefónicas pagadas. No cambia lo que muestra el sitio. |
| Lei 12.741/2012 (tributos ao consumidor) | El valor aproximado de los impuestos va en el documento fiscal o en un panel en el establecimiento, no en una página del sitio. |
| Medida Provisória 1.393/2026 | Cambia las multas del art. 57 del Código de Defensa del Consumidor. No tiene efecto en lo que muestra el sitio, y su situación (convertida en ley o no) no fue verificada. |
| eMAG (Modelo de Acessibilidade em Governo Eletrônico) | Modelo de referencia para sitios del gobierno federal. El texto y la versión vigente no se leyeron en una fuente oficial en la fecha de la verificación. |
| Lei 14.129/2021 (Governo Digital) | Los artículos sobre sitios públicos no se leyeron en detalle en la fecha de la verificación. Previsto para una próxima versión. |
| Leis estaduais e municipais | Varios estados y municipios tienen reglas propias de consumo y de accesibilidad. Esta lista cubre solo normas federales. |
| Regras de setor (saúde, finanças, profissões regulamentadas) | Las reglas sectoriales (vigilancia sanitaria, Banco Central, consejos profesionales) suman exigencias a estas. Las reglas de publicidad de los consejos profesionales están en el repositorio hermano publicidade-profissoes-regulamentadas. |
<!-- END:excluded -->

## Preguntas frecuentes

**¿Todo sitio de empresa necesita política de privacidad?**
La LGPD no usa ese nombre, pero todo sitio que trata datos personales
(formulario de contacto, boletín, cookies de análisis o de publicidad)
debe dar acceso facilitado a la información del art. 9: finalidad,
duración, responsable y contacto, uso compartido, responsabilidades y
derechos. La página de aviso de privacidad es el camino habitual.

**¿Un sitio que solo presenta servicios, sin venta en línea, necesita el
CNPJ en el pie de página?**
El Decreto 7.962/2013 lo exige a los sitios usados para ofrecer o
cerrar contratos de consumo. El sitio puramente institucional no aparece
en el decreto, pero mostrar razón social, CNPJ y dirección cuesta poco y
elimina la duda cuando el sitio recibe pedidos o presupuestos.

**¿El banner de cookies es obligatorio por ley?**
La LGPD exige una base legal para cada tratamiento; para las cookies no
necesarias suele ser el consentimiento. La guía de la ANPD describe cómo
debe recogerlo el banner. La guía no es ley: la exigencia viene de la
LGPD, y el banner es el medio práctico de cumplirla.

**¿La regla de accesibilidad vale para la pequeña empresa?**
El art. 63 de la Ley Brasileña de Inclusión alcanza los sitios de
empresas con sede o representación comercial en Brasil y no tiene corte
por tamaño en su texto.

**¿El decreto del SAC vale para mi empresa?**
Solo si la empresa es un proveedor regulado por el Poder Ejecutivo
federal que cumple los criterios de su regulador, o si ofrece servicios
financieros, de pago o de crédito por medios digitales bajo supervisión
del Banco Central. La mayoría de las empresas queda fuera; quien vende
en línea sigue debiendo la atención del Decreto 7.962/2013.

**¿Puedo usar esta lista con mis clientes?**
Sí, también comercialmente, siempre que cite la fuente (CC BY 4.0).

## Limitaciones

- No es asesoría jurídica y no reemplaza la lectura de la norma ni la
  consulta a un abogado.
- Cada norma se leyó en una fuente oficial en la fecha de la
  verificación. Las leyes y los decretos cambian: el decreto del SAC fue
  reemplazado en octubre de 2026, la LGPD fue modificada en 2026 y la
  ANPD sigue publicando reglamentos.
- Solo normas federales. Las leyes estatales y municipales, las reglas
  sectoriales (vigilancia sanitaria, Banco Central, consejos
  profesionales) y las decisiones judiciales no están cubiertas.
- La columna "Qué exigir en el sitio" es una lectura práctica del
  artículo. Cuando la lectura va más allá del texto, la fila lo indica.
- El público del art. 15 del Marco Civil (servicio en línea) es lectura
  de esta lista; la ley no habla de inicio de sesión ni de área de
  miembros.
- Las obligaciones sin efecto en el sitio (documento fiscal, multas,
  procesos internos) están fuera del alcance.

## Método

1. La lista de normas partió de las reglas federales sobre venta en
   línea, publicidad, precios, datos personales, accesibilidad, uso de
   internet, atención al consumidor y transparencia pública.
2. Cada norma se leyó en el texto oficial de planalto.gov.br o en las
   páginas de la ANPD en gov.br, en la versión consolidada cuando
   existe. Blogs, artículos de bufetes y guías de agencias no sirvieron
   como fuente de una obligación.
3. Quedaron solo los artículos que cambian lo que el sitio muestra o
   hace, cada uno con el público al que se aplica.
4. Lo que no se pudo confirmar en una fuente oficial quedó fuera o se
   escribió con salvedad, y está en
   [Evaluado y dejado fuera](#evaluado-y-dejado-fuera).

Última verificación: 2026-12-18.

## Formatos de archivo

| Archivo | Qué contiene |
|---|---|
| [`data/obrigacoes.json`](data/obrigacoes.json) | Fuente única de la lista: públicos, normas, obligaciones y lo que quedó fuera, en portugués, inglés y español |
| [`data/obrigacoes.csv`](data/obrigacoes.csv) | Una fila por obligación, generada desde el JSON, para hojas de cálculo y auditorías |
| [`data/normas.csv`](data/normas.csv) | Una fila por norma, con el enlace oficial |
| [`scripts/build.py`](scripts/build.py) | Valida el JSON (incluido que todo enlace de norma esté en un dominio oficial) y genera los CSV y las tablas de los tres README. Solo la biblioteca estándar de Python |

Para cambiar la lista, edite el JSON y ejecute:

```
python scripts/build.py
```

GitHub Actions ejecuta `python scripts/build.py --check` en cada push y
pull request, y falla si los CSV o los README están desactualizados.

## Repositorios relacionados

Otros repositorios abiertos del mismo autor:

- [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas): reglas de publicidad de los consejos profesionales de Brasil (OAB, CFM, CFO y otros) para sitios, SEO, reseñas y anuncios, la capa sectorial sobre esta lista.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 checklists verificables para crear y mantener sitios, cada punto enlazado a la documentación primaria.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): plantillas de JSON-LD para empresas de servicios brasileñas, útiles para marcar la identificación de la empresa que pide esta lista.

## Cómo contribuir

Correcciones, normas publicadas, modificadas o derogadas y sugerencias
de obligaciones para incluir son bienvenidas. Vea
[CONTRIBUTING.md](CONTRIBUTING.md) con los criterios y el formato.

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, desarrollo de sitios y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

El contenido de la lista (tablas, notas, CSV y JSON) está bajo
[Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es),
vea [LICENSE](LICENSE). El script está bajo la licencia MIT, vea
[LICENSE-CODE](LICENSE-CODE). Las leyes, decretos, resoluciones y guías
citados son textos oficiales del gobierno brasileño.
