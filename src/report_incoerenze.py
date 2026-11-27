#!/usr/bin/env python3
"""Report delle incoerenze di lemma/UPOS nei CSV di wip/ (sola lettura su wip/).

Uso: python3 src/report_incoerenze.py
Scrive report-incoerenze/report.md (sintesi) e report-incoerenze/occorrenze.csv
(una riga per ogni occorrenza da controllare).
"""
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "report-incoerenze"
UD = set("ADJ ADP ADV AUX CCONJ DET INTJ NOUN NUM PART PRON PROPN PUNCT SCONJ SYM VERB X".split())
VALID = UD | {"NVB"}
RARE_MAX, RARE_SHARE = 5, 0.05
def load_accepted():
    """(forma, UPOS) -> lemmi controllati a mano e accettati insieme."""
    path = OUT / "accettate.tsv"
    if not path.exists():
        return {}
    with open(path, encoding="utf-8", newline="") as f:
        return {(r["forma"], r["upos"]): set(r["lemmi"].split("|"))
                for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)}


ACCEPTED = load_accepted()


def empty(v):
    return v in ("", "_", None)


def load():
    rows = []
    for path in sorted((ROOT / "wip").glob("*/*.csv")):
        with open(path, encoding="utf-8-sig", newline="") as f:
            # line = numero di riga nel file (l'intestazione è la riga 1)
            for line, r in enumerate(csv.DictReader(f), start=2):
                r.update(file=str(path.relative_to(ROOT)), line=line,
                         sub=bool(re.search(r"\d[a-z]$", r["token_id"])))
                rows.append(r)
    # righe a/b senza riga principale: sono token veri, non sottorighe
    ids = {(r["file"], r["token_id"]) for r in rows}
    for r in rows:
        r["orphan"] = r["sub"] and (r["file"], r["token_id"][:-1]) not in ids
        if r["orphan"]:
            r["sub"] = False
    return rows


def context(rows, i, width=6):
    """Forme vicine della stessa unità, con il token in esame tra [[ ]]."""
    j = i
    while rows[j]["sub"]:
        j -= 1
    target = rows[j]
    def side(step):
        out, k = [], j + step
        while 0 <= k < len(rows) and len(out) < width:
            r = rows[k]
            k += step
            if r["sub"]:
                continue
            if r["file"] != target["file"] or r["tu_id"] != target["tu_id"]:
                break
            out.append(r["form"])
        return out
    return " ".join(side(-1)[::-1] + [f"[[{target['form']}]]"] + side(1))


def format_checks(rows):
    """Ritorna [(controllo, indice, dettaglio)]."""
    found = []
    # unità con code_variation: escluse dall'addestramento, quindi non si segnalano
    # i campi vuoti né le sottorighe incoerenti (dialetto)
    excluded = {(r["file"], r["tu_id"]) for r in rows
                if not r["sub"] and not empty(r.get("code_variation"))}
    parent_unit = None
    for i, r in enumerate(rows):
        u, l, f = r["upos"], r["lemma"], r["form"]
        if not r["sub"]:
            parent_unit = (r["file"], r["tu_id"])
        skip = parent_unit in excluded
        if not skip and (empty(u) or empty(l)):
            found.append(("lemma o UPOS vuoto", i, ""))
        if not empty(u) and any(p not in VALID for p in u.split("+")):
            found.append(("UPOS non valido", i, u))
        if not empty(u) and not empty(l) and u.count("+") != l.count("+"):
            found.append(("numero di parti diverso tra lemma e UPOS", i, f"{l} / {u}"))
        # parole di altre lingue: hanno il lemma della lingua indicata
        foreign = u == "X" and (r.get("code_variation") or "").startswith("Language=")
        if u == "X" and l != "x" and not foreign:
            found.append(("X con lemma diverso da x", i, l))
        if l == "x" and u != "X":
            found.append(("lemma x con UPOS diverso da X", i, u))
        if u == "NVB" and l not in ("NVB", "PAUSE") and not l.startswith("(("):
            found.append(("NVB con lemma inatteso", i, l))
        if u not in ("PROPN", "NVB") and "+" not in u and l[:1].isupper() and not foreign:
            found.append(("lemma maiuscolo non PROPN", i, f"{l} / {u}"))
        if u == "PROPN" and l[:1].islower():
            found.append(("PROPN con lemma minuscolo", i, l))
        if r["orphan"]:
            found.append(("riga a/b senza riga principale", i, ""))
        if not r["sub"]:
            subs, k = [], i + 1
            while k < len(rows) and rows[k]["sub"] and rows[k]["file"] == r["file"]:
                subs.append(rows[k])
                k += 1
            if "+" in u or "+" in l:
                if not subs:
                    found.append(("forma composta senza sottorighe", i, f"{l} / {u}"))
                else:
                    sl = "+".join(s["lemma"] for s in subs)
                    su = "+".join(s["upos"] for s in subs)
                    if (sl, su) != (l, u) and not skip:
                        found.append(("sottorighe diverse dalla riga principale", i,
                                      f"principale {l} / {u}; sottorighe {sl} / {su}"))
            elif subs:
                found.append(("sottorighe con riga principale non composta", i, f"{l} / {u}"))
    return found


def lemma_variants(rows):
    """Coppie (forma, UPOS) con più lemmi. Sottorighe, X, NVB e variazione esclusi."""
    groups = defaultdict(lambda: defaultdict(list))
    for i, r in enumerate(rows):
        if (r["sub"] or empty(r["upos"]) or empty(r["lemma"])
                or r["upos"] in ("X", "NVB") or not empty(r["code_variation"])):
            continue
        groups[(r["form"].lower(), r["upos"])][r["lemma"]].append(i)
    out = []
    for (form, upos), lemmas in groups.items():
        # un lemma nuovo fa ricomparire la coppia accettata
        if len(lemmas) < 2 or set(lemmas) <= ACCEPTED.get((form, upos), set()):
            continue
        ranked = sorted(lemmas.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        total = sum(len(v) for _, v in ranked)
        top = len(ranked[0][1])
        rare = [(l, v) for l, v in ranked[1:]
                if len(v) <= RARE_MAX and len(v) / total <= RARE_SHARE and len(v) < top]
        case_only = len({l.lower() for l in lemmas}) < len(lemmas)
        if case_only and upos != "PROPN":
            prio = "A - solo maiuscole"
        elif rare:
            prio = "B - variante rara"
        else:
            prio = "C - da valutare"
        out.append(dict(form=form, upos=upos, total=total, ranked=ranked,
                        rare={l for l, _ in rare}, prio=prio))
    return sorted(out, key=lambda g: (g["prio"], -g["total"], g["form"], g["upos"]))


def esc(s):
    return s.replace("|", "\\|")


def table(groups, notes=False):
    """Con notes=True aggiunge una colonna vuota per le correzioni a mano."""
    out = ["| Forma | UPOS | Totale | Lemmi (occorrenze) |" + (" Correzione |" if notes else ""),
           "|---|---|---|---|" + ("---|" if notes else "")]
    for g in groups:
        ls = ", ".join(f"`{esc(l)}` {len(v)}" for l, v in g["ranked"])
        out.append(f"| `{esc(g['form'])}` | {g['upos']} | {g['total']} | {ls} |" + ("  |" if notes else ""))
    return out


def main():
    rows = load()
    fmt = format_checks(rows)
    variants = lemma_variants(rows)
    OUT.mkdir(exist_ok=True)

    with open(OUT / "occorrenze.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow("categoria dettaglio file riga token_id form lemma upos code_variation contesto".split())
        def emit(cat, detail, i):
            r = rows[i]
            w.writerow([cat, detail, r["file"], r["line"], r["token_id"], r["form"],
                        r["lemma"], r["upos"], r["code_variation"], context(rows, i)])
        for cat, i, detail in fmt:
            emit(cat, detail, i)
        for g in variants:
            major = g["ranked"][0][0]
            for lemma, idx in g["ranked"][1:]:
                if g["prio"].startswith("B") and lemma not in g["rare"]:
                    continue
                for i in idx:
                    emit(f"lemma {g['prio']}", f"prevalente: {major}", i)

    files = len({r["file"] for r in rows})
    md = ["# Report delle incoerenze in `wip/`", "",
          "Generato da `src/report_incoerenze.py`. Sono **segnalazioni**, non errori accertati.",
          f"File: {files}. Righe: {len(rows)}. Occorrenze da controllare: [occorrenze.csv](occorrenze.csv).",
          "", "## 1. Formato delle etichette", "",
          "| Controllo | Righe | File | Valori più frequenti |", "|---|---|---|---|"]
    by = defaultdict(list)
    for cat, i, detail in fmt:
        by[cat].append((i, detail))
    for cat, items in sorted(by.items(), key=lambda kv: -len(kv[1])):
        top = ", ".join(f"`{esc(d)}` ({n})" for d, n in
                        Counter(d for _, d in items if d).most_common(4))
        md.append(f"| {cat} | {len(items)} | {len({rows[i]['file'] for i, _ in items})} | {top} |")

    md += ["", "## 2. Stessa forma e UPOS, lemmi diversi", "",
           "Il confronto ignora le maiuscole nella forma ed esclude sottorighe, `X`, `NVB` e righe con `code_variation`. "
           "Le coppie accettate a mano sono in [accettate.tsv](accettate.tsv).", "",
           f"- **A:** i lemmi differiscono anche solo per le maiuscole (UPOS diverso da PROPN).",
           f"- **B:** almeno un lemma compare al massimo {RARE_MAX} volte e in non più del {RARE_SHARE:.0%} dei casi.",
           "- **C:** distribuzione non sbilanciata, oppure gruppo troppo piccolo per le soglie di B. Può essere ambiguità legittima, errore sistematico o un caso 1 contro 1.", "",
           "In `occorrenze.csv` ci sono le occorrenze con lemma non prevalente (per B solo le varianti rare). Il lemma prevalente non è per forza quello giusto."]
    for prio in sorted({g["prio"] for g in variants}):
        sel = [g for g in variants if g["prio"] == prio]
        md += ["", f"### {prio} ({len(sel)} coppie)", ""] + table(sel, notes=prio.startswith(("B", "C")))

    (OUT / "report.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md[:md.index("## 2. Stessa forma e UPOS, lemmi diversi")]))
    print({p: sum(g["prio"] == p for g in variants) for p in {g["prio"] for g in variants}})


if __name__ == "__main__":
    main()
