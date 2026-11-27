# Lemmatization TODO

Snapshot of progress across the four modules currently in scope (KIP, KIPasti, ParlaBO, ParlaTO).
Regenerate this file's counts/lists whenever `wip/`, `patches/` or the modules' `tsv/` change — it's a snapshot, not a live view.

## Workflow

Each conversation moves through four states (see `docs/modules/ROOT/pages/pipeline.adoc`):

1. **Not started** — never pulled out of the module's `tsv/` into `wip/<module>/<code>.csv`.
2. **In progress** — a `.csv` exists in `wip/<module>/`, but no matching patch exists yet in `patches/<module>/`.
3. **Patch ready** — `patches/<module>/<code>.vert.tsv.patch` + `.vert.tsv.recap.md` exist, not yet applied to the module's `dev`.
4. **Integrated** — transcription corrections applied and `lemma`/`upos` (with the `syntactic` rows) present in the module's `tsv/` on `dev`, `eaf` and linear files regenerated.

A conversation applied on `dev` that still has items to check by hand, or whose `eaf`/linear files could not be regenerated, stays listed under *To review by hand* until it is fixed.

## Cross-cutting checks

### Truncated words to check manually

- [ ] percento — 104 occurrences as single token `percento` (22 files) vs. 93 as separate `per` + `cento` tokens (checked 2026-07-20)

## Summary

Aggiornato il 2026-11-17: tutte le patch sono applicate sul `dev` dei moduli (commit locali, non ancora pushati; in KIPasti, ParlaBO e ParlaTO `dev` è stato portato prima a `main`).

| Module | Total conversations | Applied on `dev` | of which to review by hand | In progress | Not started |
|---|---|---|---|---|---|
| KIP | 121 | 50 | 18 | 0 | 71 |
| KIPasti | 63 | 5 | 2 | 0 | 58 |
| ParlaBO | 85 | 2 | 2 | 0 | 83 |
| ParlaTO | 67 | 2 | 0 | 0 | 65 |
| **Total** | **336** | **59** | **22** | **0** | **277** |

Senza nulla da rivedere (37): BOA1001, BOA1002, BOA1003, BOA1004, BOA1005, BOA1006, BOA1007, BOA1008, BOA1009, BOA1010, BOA1011, BOA1012, BOA1014, BOA1015, BOA1017, BOA1025, BOA3001, BOA3004, BOA3010, BOA3011, BOA3012, BOA3013, BOA3015, BOA3016, BOA3017, BOC1008, BOC1009, BOD1001, BOD1003, BOD1005, TOA3006, TOD1005, KPC001, KPC003, KPC008, PTA002, PTB005.

Patch di aggiornamento rigenerate dopo la revisione, **da applicare su `dev`** (il TSV su `dev` è quello di prima della revisione): [BOA1011](patches/KIP/BOA1011.vert.tsv.recap.md), [BOA3017](patches/KIP/BOA3017.vert.tsv.recap.md).

## To review by hand

Patch già applicate su `dev` che richiedono un intervento manuale nel TSV. *To check* = voci `[ ]` del recap con `da verificare` (overlaps/prolongations dei token eliminati da riassegnare a mano, forme non derivabili dallo span); le voci `[ ]` di solo lemma/upos nelle conversazioni già integrate sono informative e non contano. Il `.review.csv` è la copia del CSV con le colonne `merge`/`note`; il TSV è quello su `dev` da correggere. Dopo ogni correzione: rilanciare `sync.py` (vedi `docs/modules/ROOT/pages/pipeline.adoc`, passo 5).

### 1. eaf e lineari non rigenerati (13)

`sync.py --from-vert` si ferma con *unit senza `Begin=/End=` in `align`*: il TSV su `dev` è già patchato, ma `eaf/` e `linear-*` sono ancora quelli vecchi. Va corretto il TSV, poi rilanciato `sync.py` e committato.

| Conversation | Module | To check | Conflicts | Blocco | Files |
|---|---|---|---|---|---|
| BOA3021 | KIP | 22 | 0 | speaker diversi nella stessa unità | [recap](patches/KIP/BOA3021.vert.tsv.recap.md) · [review](patches/KIP/BOA3021.review.csv) · [tsv](../moduli/KIP/tsv/BOA3021.vert.tsv) |
| BOC1001 | KIP | 1 | 0 | speaker diversi nella stessa unità | [recap](patches/KIP/BOC1001.vert.tsv.recap.md) · [review](patches/KIP/BOC1001.review.csv) · [tsv](../moduli/KIP/tsv/BOC1001.vert.tsv) |
| BOD2007 | KIP | 24 | 0 | speaker diversi nella stessa unità | [recap](patches/KIP/BOD2007.vert.tsv.recap.md) · [review](patches/KIP/BOD2007.review.csv) · [tsv](../moduli/KIP/tsv/BOD2007.vert.tsv) |
| TOA1006 | KIP | 72 | 0 | speaker diversi nella stessa unità | [recap](patches/KIP/TOA1006.vert.tsv.recap.md) · [review](patches/KIP/TOA1006.review.csv) · [tsv](../moduli/KIP/tsv/TOA1006.vert.tsv) |
| TOA3008 | KIP | 2 | 0 | speaker diversi nella stessa unità | [recap](patches/KIP/TOA3008.vert.tsv.recap.md) · [review](patches/KIP/TOA3008.review.csv) · [tsv](../moduli/KIP/tsv/TOA3008.vert.tsv) |
| TOC1006 | KIP | 1 | 0 | speaker diversi nella stessa unità | [recap](patches/KIP/TOC1006.vert.tsv.recap.md) · [review](patches/KIP/TOC1006.review.csv) · [tsv](../moduli/KIP/tsv/TOC1006.vert.tsv) |
| TOD1005bis | KIP | 36 | 0 | speaker diversi nella stessa unità | [recap](patches/KIP/TOD1005bis.vert.tsv.recap.md) · [review](patches/KIP/TOD1005bis.review.csv) · [tsv](../moduli/KIP/tsv/TOD1005bis.vert.tsv) |
| BOA3018 | KIP | 2 | 0 | speaker diversi nella stessa unità (147, 198, 685) | [recap](patches/KIP/BOA3018.vert.tsv.recap.md) · [review](patches/KIP/BOA3018.review.csv) · [tsv](../moduli/KIP/tsv/BOA3018.vert.tsv) |
| BOD1004 | KIP | 2 | 0 | token aggiunti senza `tu_id` né tempi | [recap](patches/KIP/BOD1004.vert.tsv.recap.md) · [review](patches/KIP/BOD1004.review.csv) · [tsv](../moduli/KIP/tsv/BOD1004.vert.tsv) |
| BOD2005 | KIP | 3 | 0 | token aggiunti senza `tu_id` né tempi | [recap](patches/KIP/BOD2005.vert.tsv.recap.md) · [review](patches/KIP/BOD2005.review.csv) · [tsv](../moduli/KIP/tsv/BOD2005.vert.tsv) |
| TOA3010 | KIP | 1 | 0 | token aggiunti senza `tu_id` né tempi | [recap](patches/KIP/TOA3010.vert.tsv.recap.md) · [review](patches/KIP/TOA3010.review.csv) · [tsv](../moduli/KIP/tsv/TOA3010.vert.tsv) |
| TOD1002 | KIP | 3 | 0 | token aggiunti senza `tu_id` né tempi | [recap](patches/KIP/TOD1002.vert.tsv.recap.md) · [review](patches/KIP/TOD1002.review.csv) · [tsv](../moduli/KIP/tsv/TOD1002.vert.tsv) |
| TOD1008 | KIP | 1 | 0 | token aggiunti senza `tu_id` né tempi | [recap](patches/KIP/TOD1008.vert.tsv.recap.md) · [review](patches/KIP/TOD1008.review.csv) · [tsv](../moduli/KIP/tsv/TOD1008.vert.tsv) |

### 2. Molte voci da verificare (6)

| Conversation | Module | To check | Conflicts | Files |
|---|---|---|---|---|
| BOD2018 | KIP | 37 | 0 | [recap](patches/KIP/BOD2018.vert.tsv.recap.md) · [review](patches/KIP/BOD2018.review.csv) · [tsv](../moduli/KIP/tsv/BOD2018.vert.tsv) |
| TOD1016 | KIP | 33 | 0 | [recap](patches/KIP/TOD1016.vert.tsv.recap.md) · [review](patches/KIP/TOD1016.review.csv) · [tsv](../moduli/KIP/tsv/TOD1016.vert.tsv) |
| PBB004 | ParlaBO | 20 | 0 | [recap](patches/ParlaBO/PBB004.vert.tsv.recap.md) · [review](patches/ParlaBO/PBB004.review.csv) · [tsv](../moduli/ParlaBO/tsv/PBB004.vert.tsv) |
| BOD2009 | KIP | 6 | 0 | [recap](patches/KIP/BOD2009.vert.tsv.recap.md) · [review](patches/KIP/BOD2009.review.csv) · [tsv](../moduli/KIP/tsv/BOD2009.vert.tsv) |
| PBC007 | ParlaBO | 6 | 0 | [recap](patches/ParlaBO/PBC007.vert.tsv.recap.md) · [review](patches/ParlaBO/PBC007.review.csv) · [tsv](../moduli/ParlaBO/tsv/PBC007.vert.tsv) |
| KPC004 | KIPasti | 3 | 0 | [recap](patches/KIPasti/KPC004.vert.tsv.recap.md) · [review](patches/KIPasti/KPC004.review.csv) · [tsv](../moduli/KIPasti/tsv/KPC004.vert.tsv) |

### 3. Poche voci da verificare (3)

| Conversation | Module | To check | Conflicts | Files |
|---|---|---|---|---|
| BOC1005 | KIP | 1 | 0 | [recap](patches/KIP/BOC1005.vert.tsv.recap.md) · [review](patches/KIP/BOC1005.review.csv) · [tsv](../moduli/KIP/tsv/BOC1005.vert.tsv) |
| BOD1011 | KIP | 1 | 0 | [recap](patches/KIP/BOD1011.vert.tsv.recap.md) · [review](patches/KIP/BOD1011.review.csv) · [tsv](../moduli/KIP/tsv/BOD1011.vert.tsv) |
| KPN014 | KIPasti | 1 | 0 | [recap](patches/KIPasti/KPN014.vert.tsv.recap.md) · [review](patches/KIPasti/KPN014.review.csv) · [tsv](../moduli/KIPasti/tsv/KPN014.vert.tsv) |

## Integrated (earlier rounds)



Applied on KIP `dev` (commits of `moduli/KIP`; "—" = nothing to do for that step):

| Conversation | Date | Transcription corrections | Lemma, upos, syntactic rows | eaf and linear |
|---|---|---|---|---|
| BOA1001 | 2026-10-28 | `b505d91` | `8a27e82` | `b505d91` |
| BOA1002 | 2026-10-29 | `a14c76e` | `47c2555` | `ff396f0` |
| BOA1003 | 2026-10-29 | `14d3b01` | `47c2555` | `ff396f0` |
| BOA1004 | 2026-10-29 | `d7d5d42`, `1545d75` | `47c2555` | `ff396f0` |
| BOA1005 | 2026-10-30 | `a3f487f` | `54f767e` | `f682d55` |
| BOA1006 | 2026-10-30 | `03c9d1f` | `54f767e` | `f682d55` |
| BOA1007 | 2026-10-30 | `83c4acf` | `54f767e` | `f682d55` |
| BOA1008 | 2026-10-30 | — | `54f767e` | — |
| BOA1009 | 2026-10-30 | `4c32806` | `d43655b` | `62c1ffd` |
| BOA1010 | 2026-10-30 | `3e5dfa6` | `dea2d38` | `3725f87` |
| BOA1012 | 2026-11-01 | `f1e1fc8` | `64848fd` | `3d1cac7` |
| BOA1014 | 2026-11-01 | `415d5af` | `64848fd` | `3d1cac7` |
| BOA1015 | 2026-11-01 | `c3be461` | `804d79f` | `d914303` |
| BOA1017 | 2026-11-01 | — | `64848fd` | — |
| BOA1025 | 2026-11-01 | `6db7a59` | `64848fd` | `3d1cac7` |
| BOA3001 | 2026-11-01 | `78775cf` | `ff23e61` | `6bb111a` |
| BOA3004 | 2026-11-01 | `0828b93` | `ff23e61` | `6bb111a` |
| BOA3010 | 2026-11-01 | `ad2c5af` | `3a3501d` | `28d41ea` |
| BOA3011 | 2026-11-01 | `dbb0741` | `18e3d37` | `c18e8dc` |
| BOA3012 | 2026-11-01 | — | `18e3d37` | — |
| BOA3013 | 2026-11-01 | `516410e` | `18e3d37` | `c18e8dc` |
| BOA3015 | 2026-11-01 | `63ed8ca` | `18e3d37` | `c18e8dc` (+ `6cb4dc4`) |

BOA3004: `525-0` is now a `((ride))`; the overlap group 136 now has the whole-token overlap `X(136)` on it, check it. The overlaps of the deleted `6-3` (guesses) have to be assigned by hand.

BOA1015: `23-2` (a pause that was between `venti` and `cinque`, now merged into `venticinque`) comes after the word; the overlaps of the deleted `24-7` and `176-13` have to be assigned by hand.

BOA1009: the overlaps of `17-1` (group 6, whose other member `18-0` is gone) and of the deleted `156-4`, `157-0`, `157-1` still have to be assigned by hand in the tsv.

## In progress (finish these next)

Nothing pending — every `wip/` CSV has a patch applied on `dev`.

## Not started

### KIP (71)

BOA1013, BOA1016, BOA1018, BOA3002, BOA3003, BOA3006, BOA3007, BOA3019, BOA3020, BOC1002, BOC1003, BOC1004, BOC1006, BOC1007, BOD1006, BOD1007, BOD1009, BOD1010, BOD2001, BOD2003, BOD2006, BOD2008, BOD2010, BOD2011, BOD2013, BOD2014, BOD2015, BOD2016, BOD2017, BOD2019, TOA1001, TOA1002, TOA1003, TOA1004, TOA1005, TOA3001, TOA3002, TOA3003, TOA3004, TOA3005, TOA3007, TOA3009, TOA3011, TOA3012, TOA3013, TOA3014, TOC1001, TOC1002, TOC1003, TOC1004, TOC1005, TOC1007, TOD1014, TOD1015, TOD1017, TOD2001, TOD2002, TOD2003, TOD2004, TOD2005, TOD2006, TOD2007, TOD2008, TOD2009, TOD2010, TOD2011, TOD2012, TOD2013, TOD2014, TOD2015, TOD2016

### KIPasti (58)

KPC002, KPC005, KPC006, KPC007, KPC009, KPC011, KPN001, KPN002, KPN003, KPN004, KPN005, KPN006, KPN007, KPN009, KPN010, KPN011, KPN012, KPN013, KPN015, KPN016, KPN017, KPN018, KPN019, KPN020, KPN021, KPN022, KPN023, KPN024, KPN025, KPN026, KPN027, KPN028, KPN029, KPN030, KPN031, KPS001, KPS002, KPS003, KPS004, KPS005, KPS006, KPS007, KPS008, KPS009, KPS010, KPS011, KPS012, KPS013, KPS014, KPS015, KPS016, KPS017, KPS018, KPS021, KPS022, KPS023, KPS024, KPS025

### ParlaBO (83)

PBA001, PBA002, PBA003, PBA004, PBA005, PBA006, PBA007, PBA008, PBA009, PBA010, PBA011, PBA012, PBA013, PBA014, PBA015, PBA016, PBA017, PBA018, PBA019, PBA020, PBA021, PBA025, PBA026, PBA027, PBA028, PBA029, PBA030, PBB001, PBB002, PBB003, PBB005, PBB006, PBB007, PBB008, PBB009, PBB010, PBB011, PBB012, PBB013, PBB014, PBB015, PBB016, PBB017, PBB018, PBB019, PBB020, PBB021, PBB022, PBB023, PBB024, PBB025, PBB026, PBB027, PBB028, PBB029, PBB030, PBB031, PBB032, PBB033, PBC001, PBC002, PBC003, PBC004, PBC005, PBC006, PBC008, PBC009, PBC010, PBC011, PBC012, PBC013, PBC014, PBC015, PBC016, PBC017, PBC018, PBC019, PBC020, PBC021, PBC022, PBC023, PBC024, PBC025

### ParlaTO (65)

PTA001, PTA003, PTA005, PTA006, PTA007, PTA012, PTA013, PTA015, PTA016, PTA017, PTA018, PTB001, PTB002, PTB003, PTB004, PTB007, PTB008, PTB009, PTB014, PTB015, PTB018, PTB019, PTB020, PTB021, PTB022, PTB023, PTB024, PTB025, PTB026, PTD001, PTD003, PTD004, PTD005, PTD006, PTD007, PTD008, PTD009, PTD010, PTD011, PTD012, PTD013, PTD014, PTD015, PTD016, PTD017, PTD019, PTD020, PTD021, PTD022, TOD2001, TOD2002, TOD2003, TOD2004, TOD2005, TOD2006, TOD2007, TOD2008, TOD2009, TOD2010, TOD2011, TOD2012, TOD2013, TOD2014, TOD2015, TOD2016

*(Note: TOD20xx codes appear in both KIP's and ParlaTO's `metadata/conversations.tsv` — that's the source data, not a bug in this list.)*


## Migliorie
- verbi pronominali con pronome staccato (tipo me ne vado)
- lemmi delle lettere dell'alfabeto? (a bi ci ipsilon lambda)