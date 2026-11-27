#!/usr/bin/env python3
"""Ricostruisce la numerazione delle unità di BOA3018, BOA3021, TOA1006 e TOC1006.

Riferimenti: le pagine online (testo e speaker originali, senza ID né elementi
non verbali) in report-allineamento/online/ e il TSV del modulo precedente alle
patch (ID, tempi, tutte le unità). Non modifica wip/ né i moduli.

Uso: python3 src/ricostruisci_unita.py   (dopo src/confronto_unita.py)
Scrive in report-allineamento/ricostruito/:
  <conv>.unita.csv  corrispondenza online / originale / wip
  <conv>.csv        copia di wip/ con tu_id, token_id e ordine dell'originale
"""
import csv
import difflib
import re
import subprocess
from html.parser import HTMLParser

import confronto_unita as cu

WINDOW = 15
ONLINE = cu.OUT / "online"
DEST = cu.OUT / "ricostruito"


class ConversationTable(HTMLParser):
    """Righe (speaker, testo) della tabella class="conv"."""

    def __init__(self):
        super().__init__()
        self.rows, self.inside, self.row, self.cell = [], False, None, None

    def handle_starttag(self, tag, attrs):
        cls = dict(attrs).get("class") or ""
        if tag == "table":
            self.inside = cls == "conv"
        elif self.inside and tag == "tr":
            self.row = {"speaker": "", "text": ""}
        elif self.inside and tag == "td":
            self.cell = "speaker" if cls.startswith("speaker") else "text"

    def handle_endtag(self, tag):
        if tag == "td":
            self.cell = None
        elif tag == "tr" and self.inside and self.row:
            self.rows.append(self.row)
            self.row = None
        elif tag == "table":
            self.inside = False

    def handle_data(self, data):
        if self.row is not None and self.cell:
            self.row[self.cell] += data


def fold(text):
    return re.sub(r"[^\wàèéìòù~]", "", text.lower()).replace("é", "è")


def is_nonverbal(form):
    return form.startswith("((") or re.fullmatch(r"\(\.*\)|\{.*\}", form) is not None


def speech(rows):
    return fold("".join(r["form"] for r in rows if not is_nonverbal(r["form"])))


def link_online(online, orig):
    """tu originale -> indice della riga online (stesso speaker, uno a uno)."""
    keys = [(r["speaker"].strip(), fold(re.sub(r"\(\(.*?\)\)|\(\.\)", "", r["text"]))) for r in online]
    rows = [i for i, k in enumerate(keys) if k[1]]
    ids = [u for u in sorted(orig) if speech(orig[u])]
    found, used = {}, set()
    for exact in (True, False):
        for i, u in enumerate(ids):
            if u in found:
                continue
            spk, txt = orig[u][0]["speaker"], speech(orig[u])
            cands = [p for p in range(max(0, i - WINDOW), min(len(rows), i + WINDOW + 1))
                     if rows[p] not in used and keys[rows[p]][0] == spk
                     and (keys[rows[p]][1] == txt if exact
                          else cu.similarity(keys[rows[p]][1], txt) > 0.8)]
            if cands:
                best = rows[min(cands, key=lambda p: abs(p - i))]
                found[u] = best
                used.add(best)
    return found, len(ids), len(rows)


def renumber(path, mapping, orig, notes):
    """Copia di wip/ con l'unità rinumerata; le righe restano invariate nel resto."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields, rows = reader.fieldnames, list(reader)
    out, current = [], None
    for position, r in enumerate(rows):
        m = re.fullmatch(r"(\d+)-(\d+[a-z]?)", r["token_id"])
        assert m, (path, r["token_id"])
        old = int(m[1])
        new = mapping[old]
        r = dict(r)
        r["token_id"] = f"{new}-{m[2]}"
        sub = r["tu_id"] == "_" and r["span"] == "_" and m[2][-1].isalpha()
        if not sub:
            speaker = orig[new][0]["speaker"]
            if r["speaker"] not in (speaker, "_") and not set(r["speaker"] + speaker) <= set("?"):
                notes.append(f"{path.stem} {old}->{new} {r['form']}: speaker {r['speaker']} -> {speaker}")
            r["speaker"] = speaker
            r["tu_id"] = str(new)
        out.append((new, position, r))
    with open(DEST / path.name, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fields, lineterminator="\r\n" if b"\r\n" in path.read_bytes() else "\n")
        writer.writeheader()
        writer.writerows(r for _, _, r in sorted(out, key=lambda x: (x[0], x[1])))
    return len(rows)


def main():
    DEST.mkdir(parents=True, exist_ok=True)
    notes = []
    for conv, commit in cu.PATCH.items():
        parser = ConversationTable()
        parser.feed((ONLINE / f"{conv}.html").read_text(encoding="utf-8"))
        before = subprocess.run(["git", "-C", str(cu.MODULE), "show", f"{commit}~1:tsv/{conv}.vert.tsv"],
                                capture_output=True, text=True, check=True).stdout
        orig = cu.units(cu.read_tsv(before))
        linked, n_speech, n_online = link_online(parser.rows, orig)
        with open(cu.OUT / f"{conv}.csv", encoding="utf-8", newline="") as f:
            pairs = {int(r["tu_originale"]): r for r in csv.DictReader(f) if r["tu_wip"] and r["tu_originale"]}
        mapping = {int(r["tu_wip"]): o for o, r in pairs.items()}
        # il confronto deve riferirsi ai file attuali: rinumerare due volte rifarebbe gli scambi
        with open(cu.ROOT / "wip" / "KIP" / f"{conv}.csv", encoding="utf-8-sig", newline="") as f:
            now = cu.units(cu.fill_missing_units(list(csv.DictReader(f))))
        stale = [int(r["tu_wip"]) for r in pairs.values()
                 if cu.text(now.get(int(r["tu_wip"]), [])) != r["testo_wip"]]
        if stale:
            raise SystemExit(f"{conv}: wip/ è cambiato dopo il confronto (per esempio unità {stale[:5]}). "
                             "Non rinumero: la ricostruzione potrebbe essere già stata applicata.")
        assert sorted(mapping) == sorted(orig) == sorted(mapping.values()), conv

        table = []
        for u in sorted(orig):
            begin, end = cu.times(orig[u])
            online = parser.rows[linked[u]] if u in linked else None
            table.append(dict(
                tu_originale=u, speaker=cu.speakers(orig[u]), begin=begin, end=end,
                riga_online=linked[u] + 1 if online else "",
                testo_online=online["text"] if online else "",
                online="confermata" if online else
                       ("senza parlato: non presente online" if not speech(orig[u]) else "NON TROVATA"),
                testo_originale=cu.text(orig[u]), tu_wip=pairs[u]["tu_wip"],
                testo_wip=pairs[u]["testo_wip"], abbinamento_wip=pairs[u]["esito"],
                ambiguo_con=pairs[u]["ambigua_con"]))
        with open(DEST / f"{conv}.unita.csv", "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, list(table[0]))
            writer.writeheader()
            writer.writerows(table)
        n = renumber(cu.ROOT / "wip" / "KIP" / f"{conv}.csv", mapping, orig, notes)
        print(f"{conv}: unità con parlato {n_speech}, confermate online {len(linked)} "
              f"(righe online {n_online}); righe del CSV ricostruito {n}")
    print("\n".join(["speaker cambiati oltre la rinumerazione:"] + notes))


if __name__ == "__main__":
    main()
