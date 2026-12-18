# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/): patch for note, article or link
fixes, minor for new norms, requirements or audiences, major for changed
ids, audiences or file formats.

## [1.0.0] - 2026-12-18

### Added

- 39 legal requirements for the website of a Brazilian company, from 14
  federal norms (Decree 7,962/2013, Consumer Protection Code, Law
  10,962/2004, Decree 5,903/2006, LGPD, Resolutions CD/ANPD 2/2022 and
  18/2024, the ANPD cookie guidance, Brazilian Inclusion Law, Marco Civil
  da Internet, Decree 8,771/2016, Decree 13,135/2026, Access to
  Information Law and Decree 5,296/2004), each with article, official
  link, audience and what to have on the site in Portuguese, English and
  Spanish.
- Six audiences (every site, sells online, collects data, online
  service, federal SAC, public sector) and a requirement by audience
  table.
- A list of norms and topics evaluated and left out, with the reason.
- `data/obrigacoes.json` as the single source, `data/obrigacoes.csv` and
  `data/normas.csv` generated from it, and `scripts/build.py`, which
  validates the data (including official domains for every norm link)
  and writes the tables of the three READMEs.
- A GitHub Actions workflow that runs `python scripts/build.py --check` on
  every push and pull request.
