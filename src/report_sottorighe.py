#!/usr/bin/env python3
"""Report delle sottorighe delle forme composte da uniformare (sola lettura su wip/).

Convenzione: le sottorighe conservano la grafia (farcela -> far + ce + la).
- Clitici: le parti concatenate danno la forma; i clitici sono quelli dell'elenco.
- Raddoppiamento: la consonante raddoppiata non va in nessuna parte (fammi -> fa + mi).
- Preposizione + articolo: la grafia non si può conservare per concatenazione,
  quindi ogni forma deve avere sempre la stessa divisione (la prevalente).

Uso: python3 src/report_sottorighe.py
Scrive report-sottorighe/report.md e report-sottorighe/occorrenze.csv.
"""
import csv
from collections import Counter, defaultdict

from report_incoerenze import ROOT, context, esc, load

OUT = ROOT / "report-sottorighe"
SIMPLE = "mi ti si ci vi lo la li le gli ne l' m' t' s' c' v' n'".split()
CLITICS = set(SIMPLE) | set("me te se ce ve glie co".split())
DOUBLING_HOSTS = {"fa", "da", "di", "sta", "va"}  # anche in composti: rifa, ridi...
# divisioni controllate a mano e accettate: (forma, parti)
ACCEPTED = {("gielo", "glie+lo"), ("don't", "do+n't")}


def norm(s):
    return s.lower().replace("’", "'")


def segmentations(text, n):
    """Divisioni di text in n parti: ospite non vuoto + (n-1) clitici dell'elenco."""
    if n == 1:
        return [[text]] if text else []
    out = []
    for c in sorted(CLITICS, key=len, reverse=True):
        if text.endswith(c) and len(text) > len(c):
            out += [s + [c] for s in segmentations(text[:-len(c)], n - 1)]
    return out


def doubled(parts, form):
    """True se form = ospite + consonante raddoppiata + clitici (fa + mi = fammi)."""
    host, rest = parts[0], "".join(parts[1:])
    return (any(host.endswith(h) for h in DOUBLING_HOSTS) and rest[:1] not in ("", "g")
            and form == host + rest[0] + rest)


def propose(form, parts):
    """Segmentazione conforme più vicina a quella annotata, se è una sola."""
    n = len(parts)
    cands = segmentations(form, n)
    # forme con raddoppiamento: si toglie la consonante doppia
    for cand in segmentations(form, n):
        host, first = cand[0], cand[1]
        if host.endswith(first[0]) and host[:-1].endswith(tuple(DOUBLING_HOSTS)):
            cands.append([host[:-1]] + cand[1:])
    cands = [c for c in cands if "".join(c) == form or doubled(c, form)]
    if not cands:
        return None
    def score(c):
        return (doubled(c, form), sum(a == b for a, b in zip(c, parts)))
    best = max(map(score, cands))
    top = {tuple(c) for c in cands if score(c) == best}
    return list(top.pop()) if len(top) == 1 else None


def composites(rows):
    for i, r in enumerate(rows):
        if r["sub"]:
            continue
        k, subs = i + 1, []
        while k < len(rows) and rows[k]["sub"] and rows[k]["file"] == r["file"]:
            subs.append(k)
            k += 1
        if subs:
            yield i, subs


def main():
    rows = load()
    items = list(composites(rows))
    def key(i):
        return norm(rows[i]["form"])
    def parts_of(subs):
        return [norm(rows[k]["form"]) for k in subs]
    def is_prep(subs):
        return [rows[k]["upos"] for k in subs] == ["ADP", "DET"]

    table = defaultdict(Counter)
    for i, subs in items:
        if is_prep(subs) and "~" not in key(i):
            table[key(i)]["+".join(parts_of(subs))] += 1

    found = []  # (categoria, indice, subs, annotato, proposta)
    for i, subs in items:
        form, parts = key(i), parts_of(subs)
        now = "+".join(parts)
        if (form, now) in ACCEPTED:
            continue
        if "~" in form or any("~" in p for p in parts):
            found.append(("D - forma troncata", i, subs, now, ""))
        elif is_prep(subs):
            major = table[form].most_common(1)[0][0]
            if now != major:
                found.append(("C - preposizione articolata non prevalente", i, subs, now, major))
        else:
            clit_ok = all(p in CLITICS for p in parts[1:])
            joined = "".join(parts) == form
            # in un nesso di pronomi anche la prima parte deve essere un clitico
            if all(rows[k]["upos"] == "PRON" for k in subs) and parts[0] not in CLITICS | {"gie"}:
                found.append(("B - da decidere a mano", i, subs, now, ""))
                continue
            if clit_ok and (joined or doubled(parts, form)):
                # raddoppiamento scritto dentro una parte (dam + mi)
                host = parts[0]
                if not (joined and host[-1:] == parts[1][:1]
                        and host[:-1].endswith(tuple(DOUBLING_HOSTS))):
                    continue
            new = propose(form, parts)
            if new and new != parts:
                found.append(("A - correzione proposta", i, subs, now, "+".join(new)))
            else:
                found.append(("B - da decidere a mano", i, subs, now, ""))
    found.sort(key=lambda x: (x[0], key(x[1]), x[1]))

    OUT.mkdir(exist_ok=True)
    with open(OUT / "occorrenze.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow("categoria file riga token_id form upos sottorighe_righe sottorighe_attuali proposta lemma code_variation contesto".split())
        for cat, i, subs, now, new in found:
            r = rows[i]
            w.writerow([cat, r["file"], r["line"], r["token_id"], r["form"], r["upos"],
                        f"{rows[subs[0]]['line']}-{rows[subs[-1]]['line']}", now, new,
                        r["lemma"], r["code_variation"], context(rows, i)])

    md = ["# Sottorighe da uniformare", "",
          "Generato da `src/report_sottorighe.py`. Convenzione: le sottorighe **conservano la grafia**.", "",
          "- Clitici: le parti concatenate danno la forma (`farcela` → `far+ce+la`).",
          "- Raddoppiamento: la consonante in più non va in nessuna parte (`fammi` → `fa+mi`).",
          "- Preposizione + articolo: ogni forma ha sempre la stessa divisione. Il riferimento è quella prevalente.", "",
          f"Forme composte controllate: {len(items)}. Da controllare: {len(found)}. "
          "Elenco con riga, contesto e lemma: [occorrenze.csv](occorrenze.csv).", "",
          "Le proposte sono generate da regole e **vanno controllate**. Si confrontano solo le forme, "
          "senza distinguere maiuscole e tipo di apostrofo; lemma e UPOS delle sottorighe non sono controllati. "
          "Una divisione conforme alla regola può comunque essere sbagliata.", "",
          "| Categoria | Occorrenze |", "|---|---|"]
    cats = sorted({x[0] for x in found})
    md += [f"| {c} | {sum(x[0] == c for x in found)} |" for c in cats]
    for c in cats:
        md += ["", f"## {c}", "", "| Forma | Annotato | Proposta | Occorrenze | File |", "|---|---|---|---|---|"]
        g = defaultdict(list)
        for cat, i, subs, now, new in found:
            if cat == c:
                g[(key(i), now, new)].append(rows[i]["file"].split("/")[-1][:-4])
        for (form, now, new), files in sorted(g.items()):
            md.append(f"| `{esc(form)}` | `{esc(now)}` | {'`' + esc(new) + '`' if new else ''} | "
                      f"{len(files)} | {', '.join(sorted(set(files)))} |")

    md += ["", "## Tabella di riferimento: preposizioni articolate", "",
           "Divisione prevalente di ogni forma (troncamenti esclusi). Va controllata anche quando non ci sono varianti.", "",
           "| Forma | Divisione prevalente | Occorrenze | Varianti |", "|---|---|---|---|"]
    for form, c in sorted(table.items()):
        (top, n), *rest = c.most_common()
        md.append(f"| `{esc(form)}` | `{esc(top)}` | {n} | "
                  + ", ".join(f"`{esc(v)}` {m}" for v, m in rest) + " |")
    (OUT / "report.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    # inventario delle sequenze di clitici nei casi conformi o con proposta
    fixes = {i: new.split("+") for _, i, _, _, new in found if new}
    flagged = {x[1] for x in found}
    inv = Counter()
    for i, subs in items:
        if is_prep(subs) or (i in flagged and i not in fixes):
            continue
        inv["+".join(fixes.get(i, parts_of(subs))[1:])] += 1
    print("\n".join(md[:md.index("## Tabella di riferimento: preposizioni articolate")]))
    print("sequenze di clitici:", len(inv), "con meno di 5 occorrenze:",
          sum(v < 5 for v in inv.values()), inv.most_common())
    lengths = Counter("+".join(str(len(p)) for p in k.split("+")) for k in inv.elements())
    print("etichette per lunghezza:", lengths.most_common())


if __name__ == "__main__":
    main()
