**English** · [Português (Brasil)](CONTRIBUTING.pt-BR.md)

# Contributing

Thanks for helping keep this list accurate. Corrections, norms that were
published, amended or revoked, and suggestions of requirements to add are
welcome through
[GitHub Issues](https://github.com/LucasFerrazSEO/obrigacoes-legais-site-lgpd-ecommerce/issues)
or a pull request.

## Inclusion criteria

A requirement enters the list only if all of this is true:

1. It comes from a **Brazilian federal norm** (law, decree or resolution of
   the ANPD) or from an **official guide** of a federal body, marked as
   guidance.
2. The norm can be **read in an official source**: planalto.gov.br,
   gov.br (including the ANPD pages) or the Diário Oficial da União
   (in.gov.br).
3. It changes **something visible or working on a website**: a page, a
   piece of information, a button, a channel, a log. Obligations with no
   effect on the site stay out.
4. Each row cites **the article** that supports it.

Blog posts, law firm articles, agency guides and course material are not
accepted as the source of a requirement.

## How to suggest a change

Open an issue or a pull request with:

- the requirement and who it applies to;
- the norm, the article and the link to the official text;
- what changed and since when (date of publication or of entry into
  force).

## Pull requests

1. Edit only `data/obrigacoes.json`. The README tables and the CSVs are
   generated.
2. Use a new kebab-case `id` for a new requirement or norm. Existing ids do
   not change.
3. Write every text in all three languages (`pt`, `en`, `es`), with no `|`
   character.
4. Run `python scripts/build.py` and commit the files it changes.

## Rules for notes

- Say what the norm requires, with the article. Mark any interpretation as
  this list's reading.
- Do not promise rankings, AI citation or any other result.
- No affiliate, law firm, agency or consultant links.
- This list is not legal advice; notes should not read as if it were.
