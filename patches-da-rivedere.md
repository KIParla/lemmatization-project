# Patch da rivedere

Generato il 2026-11-19 dai recap in `patches/*/*.recap.md` (colonna *da verificare* = voci `[ ]` con ⚠️ nel recap). Patch totali: 59 · da rivedere: **19** (275 voci) · sistemate a mano: 3 · a posto: 37.

## Da rivedere (ordinate per numero di voci)

| Conversation | Module | Da verificare | Conflitti | Blocco | Recap | Review |
|---|---|---:|---:|---|---|---|
| TOA1006 | KIP | 72 | 0 | speaker diversi nella stessa unità | [recap](patches/KIP/TOA1006.vert.tsv.recap.md) | [review](patches/KIP/TOA1006.review.csv) |
| BOD2018 | KIP | 37 | 0 |  | [recap](patches/KIP/BOD2018.vert.tsv.recap.md) | [review](patches/KIP/BOD2018.review.csv) |
| TOD1005bis | KIP | 36 | 0 | speaker diversi nella stessa unità | [recap](patches/KIP/TOD1005bis.vert.tsv.recap.md) | [review](patches/KIP/TOD1005bis.review.csv) |
| TOD1016 | KIP | 33 | 0 |  | [recap](patches/KIP/TOD1016.vert.tsv.recap.md) | [review](patches/KIP/TOD1016.review.csv) |
| BOD2007 | KIP | 24 | 0 | speaker diversi nella stessa unità | [recap](patches/KIP/BOD2007.vert.tsv.recap.md) | [review](patches/KIP/BOD2007.review.csv) |
| BOA3021 | KIP | 22 | 0 | speaker diversi nella stessa unità | [recap](patches/KIP/BOA3021.vert.tsv.recap.md) | [review](patches/KIP/BOA3021.review.csv) |
| PBB004 | ParlaBO | 20 | 0 |  | [recap](patches/ParlaBO/PBB004.vert.tsv.recap.md) | [review](patches/ParlaBO/PBB004.review.csv) |
| BOD2009 | KIP | 6 | 0 |  | [recap](patches/KIP/BOD2009.vert.tsv.recap.md) | [review](patches/KIP/BOD2009.review.csv) |
| PBC007 | ParlaBO | 6 | 0 |  | [recap](patches/ParlaBO/PBC007.vert.tsv.recap.md) | [review](patches/ParlaBO/PBC007.review.csv) |
| BOD2005 | KIP | 3 | 0 |  | [recap](patches/KIP/BOD2005.vert.tsv.recap.md) | [review](patches/KIP/BOD2005.review.csv) |
| TOD1002 | KIP | 3 | 0 |  | [recap](patches/KIP/TOD1002.vert.tsv.recap.md) | [review](patches/KIP/TOD1002.review.csv) |
| KPC004 | KIPasti | 3 | 0 |  | [recap](patches/KIPasti/KPC004.vert.tsv.recap.md) | [review](patches/KIPasti/KPC004.review.csv) |
| BOA3018 | KIP | 2 | 0 | speaker diversi nella stessa unità (147, 198, 685) | [recap](patches/KIP/BOA3018.vert.tsv.recap.md) | [review](patches/KIP/BOA3018.review.csv) |
| BOD1004 | KIP | 2 | 0 |  | [recap](patches/KIP/BOD1004.vert.tsv.recap.md) | [review](patches/KIP/BOD1004.review.csv) |
| TOA3008 | KIP | 2 | 0 | speaker diversi nella stessa unità | [recap](patches/KIP/TOA3008.vert.tsv.recap.md) | [review](patches/KIP/TOA3008.review.csv) |
| BOC1001 | KIP | 1 | 0 | speaker diversi nella stessa unità | [recap](patches/KIP/BOC1001.vert.tsv.recap.md) | [review](patches/KIP/BOC1001.review.csv) |
| BOC1005 | KIP | 1 | 0 |  | [recap](patches/KIP/BOC1005.vert.tsv.recap.md) | [review](patches/KIP/BOC1005.review.csv) |
| BOD1011 | KIP | 1 | 0 |  | [recap](patches/KIP/BOD1011.vert.tsv.recap.md) | [review](patches/KIP/BOD1011.review.csv) |
| TOA3010 | KIP | 1 | 0 |  | [recap](patches/KIP/TOA3010.vert.tsv.recap.md) | [review](patches/KIP/TOA3010.review.csv) |

## Sistemate a mano (2026-11-19)

TOC1006 (KIP, 1 voce), TOD1008 (KIP, 1 voce), KPN014 (KIPasti, 1 voce). TOC1006 e TOD1008: TSV corretto, `eaf` e lineari rigenerati con `sync.py` (non ancora committati in `moduli/KIP`). Il numero di voci è quello del recap prima della correzione.

TOD1002, BOD1004, TOA3010, BOD2005: sbloccato il sync (ai 7 token aggiunti ho dato `tu_id`, speaker e `id`, e spostato l'`End` dell'unità sull'ultimo token); `eaf` e lineari rigenerati, non committati. Restano da fare le loro voci da verificare.

## Per modulo

| Module | Patch | Da rivedere | Voci |
|---|---:|---:|---:|
| KIP | 50 | 16 | 246 |
| KIPasti | 5 | 1 | 3 |
| ParlaBO | 2 | 2 | 26 |
| ParlaTO | 2 | 0 | 0 |

## A posto (nulla da verificare)

- **KIP** (32): BOA1001, BOA1002, BOA1003, BOA1004, BOA1005, BOA1006, BOA1007, BOA1008, BOA1009, BOA1010, BOA1011, BOA1012, BOA1014, BOA1015, BOA1017, BOA1025, BOA3001, BOA3004, BOA3010, BOA3011, BOA3012, BOA3013, BOA3015, BOA3016, BOA3017, BOC1008, BOC1009, BOD1001, BOD1003, BOD1005, TOA3006, TOD1005
- **KIPasti** (3): KPC001, KPC003, KPC008
- **ParlaBO** (0): 
- **ParlaTO** (2): PTA002, PTB005
