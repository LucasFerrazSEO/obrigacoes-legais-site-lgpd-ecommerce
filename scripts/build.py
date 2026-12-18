"""Build and validate the list of legal requirements for Brazilian business websites.

Reads data/obrigacoes.json (the only source of truth) and:

- validates every norm and requirement (unique id, required fields, known
  norm and audience, official link, notes in three languages);
- writes data/obrigacoes.csv (one row per requirement) and
  data/normas.csv (one row per norm);
- rewrites the generated blocks inside README.md, README.pt-BR.md and
  README.es.md, between the markers <!-- BEGIN:<name> --> and <!-- END:<name> -->.

Usage:
    python scripts/build.py           # validate and write
    python scripts/build.py --check   # validate and fail if anything is out of date

Standard library only. MIT license (see LICENSE-CODE).
"""

from __future__ import annotations

import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "obrigacoes.json"
REQ_CSV = ROOT / "data" / "obrigacoes.csv"
NORMS_CSV = ROOT / "data" / "normas.csv"
READMES = {"en": ROOT / "README.md", "pt": ROOT / "README.pt-BR.md", "es": ROOT / "README.es.md"}
LANGS = ("en", "pt", "es")
OFFICIAL = ("planalto.gov.br", "gov.br", "in.gov.br")

KIND = {
    "law": {"en": "Law", "pt": "Lei", "es": "Ley"},
    "decree": {"en": "Decree", "pt": "Decreto", "es": "Decreto"},
    "resolution": {"en": "ANPD resolution", "pt": "Resolução da ANPD", "es": "Resolución de la ANPD"},
    "guidance": {"en": "Guidance (not binding)", "pt": "Guia (orientação)", "es": "Guía (orientación)"},
}
REQUIRED_NORM = ("id", "short", "title", "kind", "url", "scope", "checked")
REQUIRED_REQ = ("id", "norm", "article", "applies_to", "title", "on_site", "checked")

HEAD = {
    "matrix_first": {"en": "Requirement", "pt": "Obrigação", "es": "Obligación"},
    "norms": {
        "en": "| Norm | Type | What it covers | Checked |",
        "pt": "| Norma | Tipo | O que cobre | Conferido em |",
        "es": "| Norma | Tipo | Qué cubre | Verificado el |",
    },
    "reqs": {
        "en": "| Requirement | Article | Applies to | What to have on the site |",
        "pt": "| Obrigação | Artigo | A quem se aplica | O que exigir no site |",
        "es": "| Obligación | Artículo | A quién se aplica | Qué exigir en el sitio |",
    },
    "official": {"en": "Official text", "pt": "Texto oficial", "es": "Texto oficial"},
    "learn": {
        "en": "Learn more (Brazilian Portuguese)",
        "pt": "Saiba mais",
        "es": "Más información (en portugués de Brasil)",
    },
    "checked": {"en": "Checked on", "pt": "Conferido em", "es": "Verificado el"},
    "caveat": {"en": "Caveat", "pt": "Ressalva", "es": "Salvedad"},
    "excluded": {
        "en": "| Norm or topic | Why it is not in the list |",
        "pt": "| Norma ou tema | Por que ficou de fora |",
        "es": "| Norma o tema | Por qué quedó fuera |",
    },
}


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def check_text(where: str, obj: dict) -> None:
    if not isinstance(obj, dict):
        fail(f"{where}: expected an object with pt, en and es")
    for lang in LANGS:
        if not obj.get(lang):
            fail(f"{where}: missing text in {lang}")
        if "|" in obj[lang]:
            fail(f"{where}: text in {lang} contains a pipe")


def check_id(where: str, value: str) -> None:
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", value):
        fail(f"{where}: id {value!r} must be kebab-case")


def check_url(where: str, url: str) -> None:
    host = re.sub(r"^https://([^/]+).*$", r"\1", url)
    if not url.startswith("https://") or not any(host == d or host.endswith("." + d) for d in OFFICIAL):
        fail(f"{where}: url must be https on an official domain ({', '.join(OFFICIAL)}): {url}")


def load() -> dict:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    audiences = data["audiences"]
    for key, label in audiences.items():
        check_id(f"audience {key}", key.replace("_", "-"))
        check_text(f"audience {key}", label["label"])
        check_text(f"audience {key} description", label["description"])
    norms: dict[str, dict] = {}
    for n in data["norms"]:
        nid = n.get("id", "?")
        for key in REQUIRED_NORM:
            if key not in n:
                fail(f"norm {nid}: missing field {key}")
        check_id(f"norm {nid}", nid)
        if nid in norms:
            fail(f"duplicate norm id {nid}")
        if n["kind"] not in KIND:
            fail(f"norm {nid}: kind {n['kind']!r} not in {sorted(KIND)}")
        check_url(f"norm {nid}", n["url"])
        check_text(f"norm {nid} title", n["title"])
        check_text(f"norm {nid} scope", n["scope"])
        if n.get("caveat"):
            check_text(f"norm {nid} caveat", n["caveat"])
        if n.get("learn_more") and not n["learn_more"].startswith("https://"):
            fail(f"norm {nid}: learn_more must start with https://")
        norms[nid] = n
    seen: set[str] = set()
    for r in data["requirements"]:
        rid = r.get("id", "?")
        for key in REQUIRED_REQ:
            if key not in r:
                fail(f"{rid}: missing field {key}")
        check_id(rid, rid)
        if rid in seen:
            fail(f"duplicate requirement id {rid}")
        seen.add(rid)
        if r["norm"] not in norms:
            fail(f"{rid}: norm {r['norm']!r} not declared")
        if "|" in r["article"]:
            fail(f"{rid}: article contains a pipe")
        if not r["applies_to"]:
            fail(f"{rid}: applies_to is empty")
        for a in r["applies_to"]:
            if a not in audiences:
                fail(f"{rid}: audience {a!r} not declared")
        check_text(f"{rid} title", r["title"])
        check_text(f"{rid} on_site", r["on_site"])
        if r.get("caveat"):
            check_text(f"{rid} caveat", r["caveat"])
    used = {r["norm"] for r in data["requirements"]}
    for nid in norms:
        if nid not in used:
            fail(f"norm {nid}: no requirement uses it")
    for e in data["excluded"]:
        check_text(f"excluded {e['name']}", e["reason"])
    return data


def build_req_csv(data: dict) -> str:
    norms = {n["id"]: n for n in data["norms"]}
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["id", "norm_id", "norm", "article", "applies_to", "title_pt", "title_en", "title_es",
                "on_site_pt", "on_site_en", "on_site_es", "caveat_pt", "url", "checked"])
    for r in data["requirements"]:
        n = norms[r["norm"]]
        cav = r.get("caveat", {}).get("pt", "")
        w.writerow([r["id"], n["id"], n["short"], r["article"], " ; ".join(r["applies_to"]),
                    r["title"]["pt"], r["title"]["en"], r["title"]["es"],
                    r["on_site"]["pt"], r["on_site"]["en"], r["on_site"]["es"], cav, n["url"], r["checked"]])
    return buf.getvalue()


def build_norms_csv(data: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["norm_id", "norm", "kind", "url", "scope_pt", "scope_en", "scope_es", "checked"])
    for n in data["norms"]:
        w.writerow([n["id"], n["short"], n["kind"], n["url"],
                    n["scope"]["pt"], n["scope"]["en"], n["scope"]["es"], n["checked"]])
    return buf.getvalue()


def anchor(n: dict) -> str:
    return "norm-" + n["id"]


def blocks(data: dict, lang: str) -> dict[str, str]:
    out: dict[str, str] = {}
    aud = data["audiences"]
    norms = {n["id"]: n for n in data["norms"]}

    head = f"| {HEAD['matrix_first'][lang]} | " + " | ".join(a["label"][lang] for a in aud.values()) + " |"
    lines = [head, "|" + "---|" * (len(aud) + 1)]
    for r in data["requirements"]:
        n = norms[r["norm"]]
        cells = ["✓" if a in r["applies_to"] else "" for a in aud]
        lines.append(f"| [{r['title'][lang]}](#{anchor(n)}) ({n['short']}, {r['article']}) | " + " | ".join(cells) + " |")
    out["matrix"] = "\n".join(lines)

    lines = []
    for key, a in aud.items():
        lines.append(f"- **{a['label'][lang]}** (`{key}`): {a['description'][lang]}")
    out["audiences"] = "\n".join(lines)

    lines = [HEAD["norms"][lang], "|---|---|---|---|"]
    for n in data["norms"]:
        lines.append(f"| [{n['short']}]({n['url']}) | {KIND[n['kind']][lang]} | {n['title'][lang]} | {n['checked']} |")
    out["norms"] = "\n".join(lines)

    for n in data["norms"]:
        parts = [f"<a id=\"{anchor(n)}\"></a>", "",
                 f"**{n['short']}**: {n['scope'][lang]} {HEAD['official'][lang]}: <{n['url']}>"]
        if n.get("caveat"):
            parts += ["", f"> **{HEAD['caveat'][lang]}.** {n['caveat'][lang]}"]
        parts += ["", HEAD["reqs"][lang], "|---|---|---|---|"]
        for r in data["requirements"]:
            if r["norm"] != n["id"]:
                continue
            who = ", ".join(aud[a]["label"][lang] for a in r["applies_to"])
            text = r["on_site"][lang]
            if r.get("caveat"):
                text += f" *{HEAD['caveat'][lang]}.* {r['caveat'][lang]}"
            lines_id = f"`{r['id']}`"
            parts.append(f"| {r['title'][lang]} ({lines_id}) | {r['article']} | {who} | {text} |")
        tail = f"{HEAD['checked'][lang]}: {n['checked']}."
        if n.get("learn_more"):
            tail += f" {HEAD['learn'][lang]}: <{n['learn_more']}>"
        parts += ["", tail]
        out[f"norm-{n['id']}"] = "\n".join(parts)

    lines = [HEAD["excluded"][lang], "|---|---|"]
    for e in data["excluded"]:
        lines.append(f"| {e['name']} | {e['reason'][lang]} |")
    out["excluded"] = "\n".join(lines)
    return out


def render_readme(text: str, parts: dict[str, str], path: Path) -> str:
    for name, body in parts.items():
        pattern = re.compile(rf"(<!-- BEGIN:{re.escape(name)} -->\n).*?(<!-- END:{re.escape(name)} -->)", re.S)
        if not pattern.search(text):
            fail(f"{path.name}: markers for {name} not found")
        text = pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)
    return text


def main() -> None:
    check = "--check" in sys.argv
    data = load()
    outputs = {REQ_CSV: build_req_csv(data), NORMS_CSV: build_norms_csv(data)}
    for lang, path in READMES.items():
        outputs[path] = render_readme(path.read_text(encoding="utf-8"), blocks(data, lang), path)
    stale = []
    for path, content in outputs.items():
        current = path.read_text(encoding="utf-8") if path.exists() else ""
        if current != content:
            stale.append(path.name)
            if not check:
                path.write_text(content, encoding="utf-8", newline="\n")
    if check and stale:
        fail("out of date, run python scripts/build.py: " + ", ".join(stale))
    print(f"ok: {len(data['norms'])} norms, {len(data['requirements'])} requirements, "
          f"{len(data['excluded'])} excluded" + ("" if check else f", updated: {', '.join(stale) or 'nothing'}"))


if __name__ == "__main__":
    main()
