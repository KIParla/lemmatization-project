#!/usr/bin/env python3
"""Confronta le unità di wip/ con quelle del TSV del modulo precedente alle patch.

Sola lettura su wip/ e sui moduli. Le unità sono abbinate una a una in base a
speaker e testo, non al tu_id.

Uso: python3 src/confronto_unita.py
Scrive report-allineamento/report.md e un CSV per conversazione.
"""
import csv
import difflib
import io
import re
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODULE = ROOT.parent / "moduli" / "KIP"
OUT = ROOT / "report-allineamento"
# commit della patch di trascrizione; il riferimento è il commit precedente
PATCH = {"BOA3018": "c548bbe", "BOA3021": "e2be2f0", "TOA1006": "eca9fc0", "TOC1006": "3bbff0e"}
WINDOW = 20      # distanza massima tra i tu_id abbinati
MIN_SAME = 0.5   # somiglianza minima a parità di speaker
MIN_OTHER = 0.75  # somiglianza minima con speaker diverso


def read_tsv(text):
    return list(csv.DictReader(io.StringIO(text), delimiter="\t", quoting=csv.QUOTE_NONE))


def units(rows):
    """tu_id -> righe ortografiche (senza sottorighe e righe senza tu_id)."""
    out = {}
    for r in rows:
        if (r.get("type") != "syntactic" and r["tu_id"].isdigit()
                and not r["token_id"][-1].isalpha()):
            out.setdefault(int(r["tu_id"]), []).append(r)
    return out


def fill_missing_units(rows):
    """Righe di wip/ senza tu_id: unità dal prefisso del token_id, speaker dall'unità."""
    missing = [r for r in rows if not r["tu_id"].isdigit()
               and re.fullmatch(r"\d+-\d+", r["token_id"])]
    for r in missing:
        r["tu_id"] = r["token_id"].split("-")[0]
    ids = {id(r) for r in missing}
    known = {}
    for r in rows:
        if id(r) not in ids and r["tu_id"].isdigit():
            known.setdefault(r["tu_id"], r["speaker"])
    for r in missing:
        r["speaker"] = known.get(r["tu_id"], r["speaker"])
    return rows


def text(rows):
    return " ".join(r["form"] for r in rows)


def norm(rows):
    return re.sub(r"[^\wàèéìòù~ ]", "", text(rows).lower()).replace(" ", "")


def similarity(a, b):
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def speakers(rows):
    return "+".join(sorted({r["speaker"] for r in rows}))


def times(rows):
    found = {}
    for r in rows:
        for part in (r.get("align") or "").split("|"):
            key, _, value = part.partition("=")
            if key == "Begin":
                found.setdefault(key, value)
            elif key == "End":
                found[key] = value
    return found.get("Begin", ""), found.get("End", "")


def match(wip, orig):
    """Abbinamento uno a uno: prima stesso speaker, poi gli altri."""
    pairs = {}
    used = set()
    nw = {u: norm(r) for u, r in wip.items()}
    no = {u: norm(r) for u, r in orig.items()}
    cands = [(similarity(nw[w], no[o]), w, o)
             for w in wip for o in range(w - WINDOW, w + WINDOW + 1) if o in orig]
    for same, minimum in ((True, MIN_SAME), (False, MIN_OTHER)):
        pool = [(s, w, o) for s, w, o in cands
                if s >= minimum and (speakers(wip[w]) == speakers(orig[o])) == same]
        # a parità di somiglianza: stesso id, poi il più vicino
        for s, w, o in sorted(pool, key=lambda c: (-c[0], abs(c[1] - c[2]), c[1], c[2])):
            if w not in pairs and o not in used:
                pairs[w] = (o, s)
                used.add(o)
    # candidati ugualmente buoni: stesso speaker e somiglianza non inferiore
    ambiguous = {}
    for w, (o, s) in pairs.items():
        ambiguous[w] = sorted(k for c, ww, k in cands if ww == w and k != o and c >= s
                              and speakers(orig[k]) == speakers(wip[w]))
    return pairs, ambiguous


def main():
    OUT.mkdir(exist_ok=True)
    md = ["# Confronto delle unità tra `wip/` e modulo KIP", "",
          "Generato da `src/confronto_unita.py` (sola lettura). Riferimento: il TSV precedente al commit "
          "della patch di trascrizione. «Ora» è il file TSV presente nella copia locale del modulo.", "",
          "L'abbinamento è **automatico**, per speaker e testo, entro "
          f"{WINDOW} posizioni. Va controllato, in particolare per le righe ambigue e quelle con testo modificato. "
          "Per le righe di `wip/` senza `tu_id`, l'unità viene dal prefisso del `token_id` e lo speaker "
          "dall'unità (solo in memoria). "
          "Con testi identici dello stesso speaker si preferisce lo stesso `tu_id`, poi il più vicino.", ""]
    summary = ["| Conversazione | Unità wip | Unità originali | Stesso ID | ID diverso | ID diverso, ambigue "
               "| Speaker diverso | Senza abbinamento (wip / originale) |", "|---|---|---|---|---|---|---|---|"]
    details = []
    for conv, commit in PATCH.items():
        path = f"tsv/{conv}.vert.tsv"
        before = subprocess.run(["git", "-C", str(MODULE), "show", f"{commit}~1:{path}"],
                                capture_output=True, text=True, check=True).stdout
        orig = units(read_tsv(before))
        now = units(read_tsv((MODULE / path).read_text(encoding="utf-8")))
        with open(ROOT / "wip" / "KIP" / f"{conv}.csv", encoding="utf-8-sig", newline="") as f:
            wip = units(fill_missing_units(list(csv.DictReader(f))))
        pairs, ambiguous = match(wip, orig)

        records = []
        for w in sorted(wip):
            rec = dict(tu_wip=w, tu_originale="", esito="senza abbinamento", ambigua_con="",
                       speaker_wip=speakers(wip[w]), speaker_originale="", begin="", end="",
                       testo_wip=text(wip[w]), testo_originale="", somiglianza="",
                       originale_con_id_wip=f"{speakers(orig[w])}: {text(orig[w])}" if w in orig else "",
                       ora_id_wip=f"{speakers(now[w])}: {text(now[w])}" if w in now else "",
                       ora_id_originale="", modulo="da verificare")
            if w in pairs:
                o, s = pairs[w]
                begin, end = times(orig[o])
                if speakers(wip[w]) != speakers(orig[o]):
                    kind = "speaker diverso"
                else:
                    kind = "stesso id" if o == w else "id diverso"
                # il modulo è coerente se l'unità originale contiene il testo di wip con il suo speaker
                good = (o in now and speakers(now[o]) == speakers(orig[o])
                        and norm(now[o]) == norm(wip[w]))
                rec.update(tu_originale=o, esito=kind,
                           ambigua_con=" ".join(map(str, ambiguous[w])),
                           speaker_originale=speakers(orig[o]), begin=begin, end=end,
                           testo_originale=text(orig[o]), somiglianza=f"{s:.2f}",
                           ora_id_originale=f"{speakers(now[o])}: {text(now[o])}" if o in now else "",
                           modulo="coerente" if good else "da correggere")
            records.append(rec)
        unused = sorted(set(orig) - {o for o, _ in pairs.values()})
        for o in unused:
            begin, end = times(orig[o])
            empty = {k: "" for k in records[0]}
            empty.update(tu_originale=o, esito="originale senza abbinamento",
                         speaker_originale=speakers(orig[o]), begin=begin, end=end,
                         testo_originale=text(orig[o]),
                         ora_id_originale=f"{speakers(now[o])}: {text(now[o])}" if o in now else "",
                         modulo="da verificare")
            records.append(empty)

        with open(OUT / f"{conv}.csv", "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, list(records[0]))
            writer.writeheader()
            writer.writerows(records)

        count = Counter(r["esito"] for r in records)
        moved = [r for r in records if r["esito"] == "id diverso"]
        summary.append(
            f"| {conv} | {len(wip)} | {len(orig)} | {count['stesso id']} | {len(moved)} | "
            f"{sum(bool(r['ambigua_con']) for r in moved)} | {count['speaker diverso']} | "
            f"{count['senza abbinamento']} / {len(unused)} |")

        mapping = {r["tu_wip"]: r["tu_originale"] for r in records
                   if r["tu_wip"] != "" and r["tu_originale"] != ""}
        seen, cycles, open_chains = set(), Counter(), 0
        for start in mapping:
            if start in seen or mapping[start] == start:
                continue
            chain, k = [], start
            while k in mapping and k not in seen and mapping[k] != k:
                seen.add(k)
                chain.append(k)
                k = mapping[k]
            if k == start:
                cycles[len(chain)] += 1
            else:
                open_chains += 1
        shifts = Counter(r["tu_originale"] - r["tu_wip"] for r in moved)
        by_orig = {r["tu_originale"]: r for r in records if r["tu_originale"] != ""}
        gaps = [abs(float(r["begin"]) - float(by_orig[r["tu_wip"]]["begin"])) for r in moved
                if r["tu_wip"] in by_orig and r["begin"] and by_orig[r["tu_wip"]]["begin"]]
        mixed = sum(len({x["speaker"] for x in v}) > 1 for v in now.values())
        status = Counter(r["modulo"] for r in records)

        details += [f"## {conv}", "", f"[{conv}.csv]({conv}.csv)", "",
                    "- Scambi chiusi tra ID (numero di unità coinvolte → quanti): "
                    + (", ".join(f"{n} → {c}" for n, c in sorted(cycles.items())) or "nessuno")
                    + f". Catene non chiuse: {open_chains}.",
                    "- Spostamento `tu_originale − tu_wip`: "
                    + ", ".join(f"{d:+d} ({n})" for d, n in sorted(shifts.items())) + ".",
                    f"- Differenza tra l'inizio dell'unità abbinata e di quella che in origine aveva l'ID di "
                    f"`wip/`: massimo {max(gaps, default=0):.3f} s ({len(gaps)} unità confrontate).",
                    f"- Unità del modulo con più speaker, ora: {mixed}.",
                    "- Stato del modulo (testo e speaker, ignorando punteggiatura, maiuscole e divisioni "
                    "tra parole): " + ", ".join(f"{k} {v}" for k, v in sorted(status.items())) + ".", "",
                    "### Unità con ID diverso o speaker diverso", "",
                    "| tu wip | tu originale | Speaker | Testo in wip | Ora nel modulo, all'ID di wip | Ambigua con |",
                    "|---|---|---|---|---|---|"]
        for r in records:
            if r["esito"] in ("id diverso", "speaker diverso"):
                cut = lambda s: (s[:60] + "…" if len(s) > 60 else s).replace("|", "\\|")
                spk = (r["speaker_wip"] if r["speaker_wip"] == r["speaker_originale"]
                       else f"{r['speaker_wip']} ≠ {r['speaker_originale']}")
                details.append(f"| {r['tu_wip']} | {r['tu_originale']} | {spk} | {cut(r['testo_wip'])} | "
                               f"{cut(r['ora_id_wip'])} | {r['ambigua_con']} |")
        rest = [r for r in records if "senza abbinamento" in r["esito"]]
        if rest:
            details += ["", "### Senza abbinamento", "", "| Lato | tu | Speaker | Testo |", "|---|---|---|---|"]
            for r in rest:
                side = "wip" if r["tu_wip"] != "" else "originale"
                details.append(f"| {side} | {r['tu_wip'] if side == 'wip' else r['tu_originale']} | "
                               f"{r['speaker_' + side]} | {r['testo_' + side][:80]} |")
        details.append("")

    columns = ["", "## Colonne dei CSV", "",
               "- `tu_wip` → `tu_originale`: la corrispondenza proposta.",
               "- `originale_con_id_wip`: che cosa c'era in origine sotto il numero usato in `wip/`.",
               "- `ora_id_wip`, `ora_id_originale`: che cosa contiene oggi il modulo ai due ID.",
               "- `begin`, `end`: tempi dell'unità originale abbinata.",
               "- `modulo`: `coerente` se oggi l'unità originale contiene il testo di `wip/` con il suo speaker. "
               "`da correggere` comprende anche differenze di sole singole parole.", ""]
    (OUT / "report.md").write_text("\n".join(md + summary + columns + details), encoding="utf-8")
    print("\n".join(summary))
    for line in details:
        if line.startswith(("##", "- ")):
            print(line)


if __name__ == "__main__":
    main()
