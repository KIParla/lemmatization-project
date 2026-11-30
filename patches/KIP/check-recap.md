# Patch Check Recap — KIP

**50** files · **50** changed · **26** needing review · **24** clean · **161** check items · **4120** auto edits · **26** `@nome -> [...]` anonymizations ignored

**Clean (24):** `BOA1002`, `BOA1004`, `BOA1005`, `BOA1006`, `BOA1007`, `BOA1008`, `BOA1010`, `BOA1011`, `BOA1012`, `BOA1014`, `BOA1017`, `BOA1025`, `BOA3011`, `BOA3012`, `BOA3013`, `BOA3016`, `BOA3018`, `BOC1009`, `BOD1001`, `BOD1003`, `BOD1004`, `TOA3010`, `TOC1006`, `TOD1002`

## Summary — files needing review (26)

| File | Pos WARN | Deleted feat | Time conflict | Form != span | Errors | Auto-applied | Link |
|---|---:|---:|---:|---:|---:|---:|---|
| `TOD1005bis` | 0 | 0 | 8 | 33 | 0 | 263 | [TOD1005bis.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv) |
| `BOA3017` | 1 | 0 | 6 | 26 | 0 | 189 | [BOA3017.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv) |
| `TOD1016` | 0 | 0 | 0 | 32 | 0 | 19 | [TOD1016.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv) |
| `BOD1005` | 0 | 0 | 0 | 8 | 0 | 52 | [BOD1005.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD1005.vert.tsv) |
| `BOC1001` | 4 | 0 | 0 | 1 | 0 | 34 | [BOC1001.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOC1001.vert.tsv) |
| `BOA3021` | 1 | 0 | 0 | 3 | 0 | 93 | [BOA3021.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3021.vert.tsv) |
| `TOD1005` | 1 | 0 | 0 | 3 | 0 | 90 | [TOD1005.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005.vert.tsv) |
| `BOA1001` | 0 | 0 | 0 | 3 | 0 | 41 | [BOA1001.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1001.vert.tsv) |
| `BOC1005` | 2 | 0 | 0 | 1 | 0 | 103 | [BOC1005.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOC1005.vert.tsv) |
| `BOD1011` | 0 | 0 | 0 | 3 | 0 | 109 | [BOD1011.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD1011.vert.tsv) |
| `BOD2018` | 0 | 0 | 0 | 3 (+26 anon) | 0 | 70 | [BOD2018.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD2018.vert.tsv) |
| `TOA3008` | 0 | 0 | 0 | 3 | 0 | 65 | [TOA3008.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOA3008.vert.tsv) |
| `BOA1009` | 0 | 0 | 2 | 0 | 0 | 41 | [BOA1009.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1009.vert.tsv) |
| `BOA3001` | 1 | 0 | 0 | 1 | 0 | 65 | [BOA3001.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3001.vert.tsv) |
| `BOA3010` | 0 | 0 | 0 | 2 | 0 | 44 | [BOA3010.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3010.vert.tsv) |
| `BOD2009` | 0 | 0 | 0 | 2 | 0 | 49 | [BOD2009.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD2009.vert.tsv) |
| `TOD1008` | 0 | 0 | 0 | 2 | 0 | 90 | [TOD1008.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1008.vert.tsv) |
| `BOA1003` | 1 | 0 | 0 | 0 | 0 | 8 | [BOA1003.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1003.vert.tsv) |
| `BOA1015` | 1 | 0 | 0 | 0 | 0 | 18 | [BOA1015.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1015.vert.tsv) |
| `BOA3004` | 1 | 0 | 0 | 0 | 0 | 189 | [BOA3004.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3004.vert.tsv) |
| `BOA3015` | 0 | 0 | 0 | 1 | 0 | 48 | [BOA3015.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3015.vert.tsv) |
| `BOC1008` | 0 | 0 | 0 | 1 | 0 | 29 | [BOC1008.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOC1008.vert.tsv) |
| `BOD2005` | 0 | 0 | 0 | 1 | 0 | 180 | [BOD2005.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD2005.vert.tsv) |
| `BOD2007` | 0 | 0 | 0 | 1 | 0 | 75 | [BOD2007.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD2007.vert.tsv) |
| `TOA1006` | 0 | 0 | 0 | 1 | 0 | 32 | [TOA1006.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOA1006.vert.tsv) |
| `TOA3006` | 0 | 0 | 0 | 1 | 0 | 37 | [TOA3006.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOA3006.vert.tsv) |

## 1. Positional & Jefferson syntax warnings (13)

- [ ] **BOA1003** · unit `60` [wip_csv] — unbalanced <>: pace not recomputed · edit WIP: [BOA1003.csv#L402](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1003.csv#L402) · TSV: [BOA1003.vert.tsv#L402](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1003.vert.tsv#L402)
  - unit: `>sì. sì. no io xx mi iscrivo regolarmente e oggi le mando … (18 tok) … stesso] va bene,`
- [ ] **BOA1015** · unit `147` [wip_csv / tsv_after_apply] — 2 overlap bracket(s), 3 overlap number(s) in the reference · edit WIP: [BOA1015.csv#L910](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1015.csv#L910) · TSV: [BOA1015.vert.tsv#L910](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1015.vert.tsv#L910)
  - before: `[e~] e quindi lei fa una specie di interprete [anche e] prima ovviamente n~ non avv[eniva],`
  - after: `a e quindi lei fa una specie di interprete [anche e] prima ovviamente n~ non avv[eniva],`
- [ ] **BOA3001** · unit `743` [wip_csv / tsv_after_apply] — 4 overlap bracket(s), 3 overlap number(s) in the reference · edit WIP: [BOA3001.csv#L4390](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3001.csv#L4390) · TSV: [BOA3001.vert.tsv#L4390](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3001.vert.tsv#L4390)
  - before: `[in bi]blioteca ci son tutti in biblioteca. in bi[blioteca possiamo beccare] (.) … (21 tok) … (.) la marta`
  - after: `[in bi]blioteca ci son tutti in biblioteca. in bi[blioteca possiamo beccare] (.) … (21 tok) … [(.)] la marta`
- [ ] **BOA3004** · unit `100` [wip_csv / tsv_after_apply] — 0 overlap bracket(s), 1 overlap number(s) in the reference · edit WIP: [BOA3004.csv#L892](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3004.csv#L892) · TSV: [BOA3004.vert.tsv#L892](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3004.vert.tsv#L892)
  - before: `[xx]xxxx`
  - after: `in belmeloro otto`
- [ ] **BOA3017** · unit `623` [wip_csv] — unbalanced []: overlaps not recomputed · edit WIP: [BOA3017.csv#L2660](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L2660) · TSV: [BOA3017.vert.tsv#L2660](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L2660)
  - unit: `[s~ sai che se l' è (mangiat]o)] intero quello grosso gliel' ho … (20 tok) … n' ha lasciato]`
- [ ] **BOA3021** · unit `978` [wip_csv] — unbalanced <>: pace not recomputed · edit WIP: [BOA3021.csv#L5798](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3021.csv#L5798) · TSV: [BOA3021.vert.tsv#L5798](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3021.vert.tsv#L5798)
  - before: `c' è (.) ronaldinho quando a un certo punto c' era un … (22 tok) … prende il rosso`
  - after: `c' è (.) ronaldinho quando a un certo punto c' era un … (23 tok) … prende il rosso`
- [ ] **BOC1001** · unit `91` [wip_csv / tsv_after_apply] — 1 overlap bracket(s), 0 overlap number(s) in the reference · edit WIP: [BOC1001.csv#L781](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOC1001.csv#L781) · TSV: [BOC1001.vert.tsv#L781](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOC1001.vert.tsv#L781)
  - before: `<evangeliario> (.) evangeliario.`
  - after: `<evangeliario> [(.)] evangeliario.`
- [ ] **BOC1001** · unit `148` [wip_csv / tsv_after_apply] — 1 overlap bracket(s), 0 overlap number(s) in the reference · edit WIP: [BOC1001.csv#L1300](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOC1001.csv#L1300) · TSV: [BOC1001.vert.tsv#L1300](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOC1001.vert.tsv#L1300)
  - before: `avviamento delle tirature e anche del numero dei titoli rispetto (.) all' età nonantolana no?`
  - after: `avviamento delle tirature e anche del numero dei titoli rispetto [(.)] all' età nonantolana no?`
- [ ] **BOC1001** · unit `150` [wip_csv / tsv_after_apply] — 1 overlap bracket(s), 0 overlap number(s) in the reference · edit WIP: [BOC1001.csv#L1324](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOC1001.csv#L1324) · TSV: [BOC1001.vert.tsv#L1324](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOC1001.vert.tsv#L1324)
  - before: `e::hm e quindi xxxxxxx molto presto a, (.) a raggiungere dimensioni ragguardevoli no?`
  - after: `e::hm e quindi xxxxxxx molto presto a, [(.)] a raggiungere dimensioni ragguardevoli no?`
- [ ] **BOC1001** · unit `176` [wip_csv / tsv_after_apply] — 1 overlap bracket(s), 0 overlap number(s) in the reference · edit WIP: [BOC1001.csv#L1496](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOC1001.csv#L1496) · TSV: [BOC1001.vert.tsv#L1496](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOC1001.vert.tsv#L1496)
  - before: `xx proprio c' è una norma che prevedeva appunto (.) la la (.) compilazione`
  - after: `xx proprio c' è una norma che prevedeva appunto (.) la la [(.)] compilazione`
- [ ] **BOC1005** · unit `389` [wip_csv / tsv_after_apply] — 4 overlap bracket(s), 1 overlap number(s) in the reference · edit WIP: [BOC1005.csv#L3523](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOC1005.csv#L3523) · TSV: [BOC1005.vert.tsv#L3523](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOC1005.vert.tsv#L3523)
  - before: `[avvi]ene poi anche oggi [eh, nel senso che] i laboratori lin[guistici sono] … (40 tok) … lavoro più individuale,`
  - after: `[avvi]ene poi anche oggi [eh, nel senso che] i laboratori lin[guistici sono] … (39 tok) … lavoro più individuale,`
- [ ] **BOC1005** · unit `433` [wip_csv / tsv_after_apply] — 1 overlap bracket(s), 2 overlap number(s) in the reference · edit WIP: [BOC1005.csv#L3983](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOC1005.csv#L3983) · TSV: [BOC1005.vert.tsv#L3983](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOC1005.vert.tsv#L3983)
  - before: `[e:]: relativa al suo esame poi lei verbalizzerà::[verba]lizzerà l' esame.`
  - after: `[e:]: relativa al suo esame poi lei verbalizzerà:: l' esame.`
- [ ] **TOD1005** · unit `607` [wip_csv] — unbalanced <>: pace not recomputed · edit WIP: [TOD1005.csv#L3731](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005.csv#L3731) · TSV: [TOD1005.vert.tsv#L3731](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005.vert.tsv#L3731)
  - before: `la >popolazione> di maltaè`
  - after: `la >popolazione> di malta è`

## 2. Timestamp conflicts (16)

- [ ] **BOA1009** · unit `18` · `18-0` [tsv_after_apply] — End conflict: End=52.366 but `17-5` already has End=54.483 · edit WIP: [BOA1009.csv#L161](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1009.csv#L161) · TSV: [BOA1009.vert.tsv#L161](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1009.vert.tsv#L161)
  - before: `[pe:r],`
- [ ] **BOA1009** · unit `18` · `18-0` [tsv_after_apply] — Begin=51.92 conflict: `19-0` already has Begin=52.898 · edit WIP: [BOA1009.csv#L161](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1009.csv#L161) · TSV: [BOA1009.vert.tsv#L161](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1009.vert.tsv#L161)
  - before: `[pe:r],`
- [ ] **BOA3017** · unit `303` · `303-0` [tsv_after_apply] — End conflict: End=464.389 but `302-0` already has End=460.659 · edit WIP: [BOA3017.csv#L1443](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L1443) · TSV: [BOA3017.vert.tsv#L1443](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L1443)
  - before: `((ride))`
- [ ] **BOA3017** · unit `303` · `303-0` [tsv_after_apply] — Begin=463.479 conflict: `304-0` already has Begin=467.349 · edit WIP: [BOA3017.csv#L1443](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L1443) · TSV: [BOA3017.vert.tsv#L1443](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L1443)
  - before: `((ride))`
- [ ] **BOA3017** · unit `1166` · `1166-0` [tsv_after_apply] — End conflict: End=1814.646 but `1165-12` already has End=1815.021 · edit WIP: [BOA3017.csv#L5110](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L5110) · TSV: [BOA3017.vert.tsv#L5110](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L5110)
  - before: `[ah]`
- [ ] **BOA3017** · unit `1167` · `1167-0` [tsv_after_apply] — End conflict: End=1815.621 but `1165-12` already has End=1815.021 · edit WIP: [BOA3017.csv#L5110](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L5110) · TSV: [BOA3017.vert.tsv#L5110](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L5110)
  - before: `mh`
- [ ] **BOA3017** · unit `1167` · `1167-0` [tsv_after_apply] — Begin conflict: pending Begin=1814.296 overwritten by Begin=1815.404 · edit WIP: [BOA3017.csv#L5110](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L5110) · TSV: [BOA3017.vert.tsv#L5110](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L5110)
  - before: `mh`
- [ ] **BOA3017** · unit `1167` · `1167-0` [tsv_after_apply] — Begin=1815.404 conflict: `1168-0` already has Begin=1815.8 · edit WIP: [BOA3017.csv#L5110](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L5110) · TSV: [BOA3017.vert.tsv#L5110](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L5110)
  - before: `mh`
- [ ] **TOD1005bis** · unit `228` · `228-0` [tsv_after_apply] — End conflict: End=531.111 but `227-0` already has End=529.782 · edit WIP: [TOD1005bis.csv#L1433](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L1433) · TSV: [TOD1005bis.vert.tsv#L1433](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L1433)
  - before: `pe:o.`
- [ ] **TOD1005bis** · unit `228` · `228-0` [tsv_after_apply] — Begin=530.532 conflict: `229-0` already has Begin=531.549 · edit WIP: [TOD1005bis.csv#L1433](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L1433) · TSV: [TOD1005bis.vert.tsv#L1433](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L1433)
  - before: `pe:o.`
- [ ] **TOD1005bis** · unit `332` · `332-0` [tsv_after_apply] — End conflict: End=813.329 but `331-2` already has End=812.072 · edit WIP: [TOD1005bis.csv#L2113](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L2113) · TSV: [TOD1005bis.vert.tsv#L2113](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L2113)
  - before: `~ntonovantadue`
- [ ] **TOD1005bis** · unit `332` · `332-0` [tsv_after_apply] — Begin=812.187 conflict: `333-0` already has Begin=813.329 · edit WIP: [TOD1005bis.csv#L2113](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L2113) · TSV: [TOD1005bis.vert.tsv#L2113](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L2113)
  - before: `~ntonovantadue`
- [ ] **TOD1005bis** · unit `334` · `334-0` [tsv_after_apply] — End conflict: End=816.91 but `333-2` already has End=814.721 · edit WIP: [TOD1005bis.csv#L2116](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L2116) · TSV: [TOD1005bis.vert.tsv#L2116](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L2116)
  - before: `dieci,`
- [ ] **TOD1005bis** · unit `334` · `334-0` [tsv_after_apply] — Begin=816.48 conflict: `335-0` already has Begin=816.974 · edit WIP: [TOD1005bis.csv#L2116](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L2116) · TSV: [TOD1005bis.vert.tsv#L2116](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L2116)
  - before: `dieci,`
- [ ] **TOD1005bis** · unit `989` · `989-0` [tsv_after_apply] — End conflict: End=2527.962 but `988-1` already has End=2526.559 · edit WIP: [TOD1005bis.csv#L6563](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L6563) · TSV: [TOD1005bis.vert.tsv#L6563](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L6563)
  - before: `°ta::°`
- [ ] **TOD1005bis** · unit `989` · `989-0` [tsv_after_apply] — Begin=2527.556 conflict: `990-0` already has Begin=2529.397 · edit WIP: [TOD1005bis.csv#L6563](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L6563) · TSV: [TOD1005bis.vert.tsv#L6563](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L6563)
  - before: `°ta::°`

## 3. Form not derivable from span (excluding anonymizations) (132)

- [ ] **BOA1001** · unit `531` · `531-12` [wip_csv] — span `lingustica` -> form `lingustica` -> `linguistica` · edit WIP: [BOA1001.csv#L3774](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1001.csv#L3774) · TSV: [BOA1001.vert.tsv#L3774](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1001.vert.tsv#L3774)
  - unit: `e::h di fare delle proposte: che (.) sono fondamentalmente di di: educazione lingustica integrata.`
- [ ] **BOA1001** · unit `556` · `556-7` [wip_csv] — span `materali` -> form `materali` -> `materiali` · edit WIP: [BOA1001.csv#L3956](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1001.csv#L3956) · TSV: [BOA1001.vert.tsv#L3956](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1001.vert.tsv#L3956)
  - unit: `[ecco lì ci sar~] ci sono diversi materali nel corso degli anni insomma,`
- [ ] **BOA1001** · unit `746` · `746-3` [wip_csv] — span `lingusitici` -> form `lingusitici` -> `linguistici` · edit WIP: [BOA1001.csv#L5243](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1001.csv#L5243) · TSV: [BOA1001.vert.tsv#L5243](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1001.vert.tsv#L5243)
  - unit: `perché sui profili lingusitici secondo me può trovare delle: delle informazioni.`
- [ ] **BOA3001** · unit `386` · `386-5` [wip_csv] — span `trantase:i` -> form `trantasei` -> `trentasei` · edit WIP: [BOA3001.csv#L2090](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3001.csv#L2090) · TSV: [BOA3001.vert.tsv#L2090](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3001.vert.tsv#L2090)
  - unit: `grandissimo. lui ne aveva tipo trantase:i`
- [ ] **BOA3010** · unit `523` · `523-1` [wip_csv] — span `re` -> form `re` -> `'re` · edit WIP: [BOA3010.csv#L3284](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3010.csv#L3284) · TSV: [BOA3010.vert.tsv#L3284](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3010.vert.tsv#L3284)
  - unit: `you' re both smart cioè you' re both smart and funny?`
- [ ] **BOA3010** · unit `523` · `523-6` [wip_csv] — span `re` -> form `re` -> `'re` · edit WIP: [BOA3010.csv#L3289](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3010.csv#L3289) · TSV: [BOA3010.vert.tsv#L3289](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3010.vert.tsv#L3289)
  - unit: `you' re both smart cioè you' re both smart and funny?`
- [ ] **BOA3015** · unit `151` · `151-2` [wip_csv] — span `convita` -> form `convita` -> `convinta` · edit WIP: [BOA3015.csv#L1937](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3015.csv#L1937) · TSV: [BOA3015.vert.tsv#L1937](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3015.vert.tsv#L1937)
  - unit: `comunque son convita che ness~ c' è nessun lavoro, ti dic~ ti:: e::hm`
- [ ] **BOA3017** · unit `483` · `483-3` [wip_csv] — span `(torniamo)` -> form `torniamo` -> `tornamo` · edit WIP: [BOA3017.csv#L2109](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L2109) · TSV: [BOA3017.vert.tsv#L2109](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L2109)
  - unit: `[l]a finiremo quando (torniamo) xxxxxx`
- [ ] **BOA3017** · unit `487` · `487-1` [wip_csv] — span `mh` -> form `mh` -> `mhmh` · edit WIP: [BOA3017.csv#L2122](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L2122) · TSV: [BOA3017.vert.tsv#L2122](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L2122)
  - unit: `mh`
- [ ] **BOA3017** · unit `620` · `620-0` [wip_csv] — span `[perché` -> form `perché` -> `io` · edit WIP: [BOA3017.csv#L2637](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L2637) · TSV: [BOA3017.vert.tsv#L2637](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L2637)
  - unit: `[perché xxx] ho detto che`
- [ ] **BOA3017** · unit `623` · `623-13` [wip_csv] — span `manzo` -> form `manzo` -> `manco` · edit WIP: [BOA3017.csv#L2675](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L2675) · TSV: [BOA3017.vert.tsv#L2675](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L2675)
  - unit: `[s~ sai che se l' è (mangiat]o)] intero quello grosso gliel' ho … (20 tok) … n' ha lasciato]`
- [ ] **BOA3017** · unit `642` · `642-3` [wip_csv] — span `ti` -> form `ti` -> `ci` · edit WIP: [BOA3017.csv#L2775](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L2775) · TSV: [BOA3017.vert.tsv#L2775](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L2775)
  - unit: `non è che ti tengo: più di tanto`
- [ ] **BOA3017** · unit `647` · `647-9` [wip_csv] — span `(uovo)` -> form `uovo` -> `ovo` · edit WIP: [BOA3017.csv#L2833](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L2833) · TSV: [BOA3017.vert.tsv#L2833](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L2833)
  - unit: `mh è la cosa più bella del mondo l' (uovo) (di) pasqua`
- [ ] **BOA3017** · unit `647` · `647-10` [wip_csv] — span `(di)` -> form `di` -> `de` · edit WIP: [BOA3017.csv#L2834](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L2834) · TSV: [BOA3017.vert.tsv#L2834](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L2834)
  - unit: `mh è la cosa più bella del mondo l' (uovo) (di) pasqua`
- [ ] **BOA3017** · unit `652` · `652-8` [wip_csv] — span `perfettp` -> form `perfettp` -> `perfetto` · edit WIP: [BOA3017.csv#L2871](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L2871) · TSV: [BOA3017.vert.tsv#L2871](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L2871)
  - unit: `va bene siamo p[ari (a p~) a posto] perfettp`
- [ ] **BOA3017** · unit `668` · `668-0` [wip_csv] — span `e` -> form `e` -> `eh` · edit WIP: [BOA3017.csv#L2936](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L2936) · TSV: [BOA3017.vert.tsv#L2936](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L2936)
  - unit: `e (sì)`
- [ ] **BOA3017** · unit `687` · `687-1` [wip_csv] — span `sai` -> form `sai` -> `assai` · edit WIP: [BOA3017.csv#L3039](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L3039) · TSV: [BOA3017.vert.tsv#L3039](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L3039)
  - unit: `ma sai (stiamo) a casa per cena`
- [ ] **BOA3017** · unit `691` · `691-3` [wip_csv] — span `programmazione` -> form `programmazione` -> `proclamazione` · edit WIP: [BOA3017.csv#L3054](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L3054) · TSV: [BOA3017.vert.tsv#L3054](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L3054)
  - unit: `so che la programmazione è alle due fino alle cinque sei (poi) basta`
- [ ] **BOA3017** · unit `694` · `694-7` [wip_csv] — span `programmazione` -> form `programmazione` -> `proclamazione` · edit WIP: [BOA3017.csv#L3085](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L3085) · TSV: [BOA3017.vert.tsv#L3085](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L3085)
  - unit: `lei ha detto che c' ha la programmazione alle quattro`
- [ ] **BOA3017** · unit `759` · `759-7` [wip_csv] — span `(di)` -> form `di` -> `de` · edit WIP: [BOA3017.csv#L3305](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L3305) · TSV: [BOA3017.vert.tsv#L3305](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L3305)
  - unit: `>non< (si) capi~ ma non è pari (di) cervello >cioè<`
- [ ] **BOA3017** · unit `773` · `773-2` [wip_csv] — span `(e]ssere)` -> form `essere` -> `esse` · edit WIP: [BOA3017.csv#L3386](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L3386) · TSV: [BOA3017.vert.tsv#L3386](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L3386)
  - unit: `[>cioè< deve (e]ssere) un' intolleranza:`
- [ ] **BOA3017** · unit `774` · `774-5` [wip_csv] — span `(essere)` -> form `essere` -> `esse` · edit WIP: [BOA3017.csv#L3394](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L3394) · TSV: [BOA3017.vert.tsv#L3394](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L3394)
  - unit: `abbastanz~ >cioè< la percentuale deve (essere) alta`
- [ ] **BOA3017** · unit `798` · `798-4` [wip_csv] — span `(ci)` -> form `ci` -> `ce` · edit WIP: [BOA3017.csv#L3481](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L3481) · TSV: [BOA3017.vert.tsv#L3481](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L3481)
  - unit: `[ah (direi che ci)] (ci) (stiamo) pure a (trattene') troppo secondo me`
- [ ] **BOA3017** · unit `798` · `798-5` [wip_csv] — span `(stiamo)` -> form `stiamo` -> `stamo` · edit WIP: [BOA3017.csv#L3482](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L3482) · TSV: [BOA3017.vert.tsv#L3482](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L3482)
  - unit: `[ah (direi che ci)] (ci) (stiamo) pure a (trattene') troppo secondo me`
- [ ] **BOA3017** · unit `852` · `852-10` [wip_csv] — span `(ti)` -> form `ti` -> `te` · edit WIP: [BOA3017.csv#L3653](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L3653) · TSV: [BOA3017.vert.tsv#L3653](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L3653)
  - unit: `non sei serio con 'sti capelli. pari matto quindi non (ti) guardo`
- [ ] **BOA3017** · unit `892` · `892-10` [wip_csv] — span `t` -> form `t` -> `ti` · edit WIP: [BOA3017.csv#L3775](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L3775) · TSV: [BOA3017.vert.tsv#L3775](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L3775)
  - unit: `>quindi< s~ se mi mi vuoi chiamare troia con la t maiuscola non lo posso censurare`
- [ ] **BOA3017** · unit `902` · `902-0` [wip_csv] — span `[a` -> form `a` -> `a~` · edit WIP: [BOA3017.csv#L3801](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L3801) · TSV: [BOA3017.vert.tsv#L3801](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L3801)
  - unit: `[a doppia parente]si testa di cazzo ((ride))`
- [ ] **BOA3017** · unit `939` · `939-10` [wip_csv] — span `(ti)` -> form `ti` -> `te` · edit WIP: [BOA3017.csv#L4055](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L4055) · TSV: [BOA3017.vert.tsv#L4055](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L4055)
  - unit: `[ma io] le cose mie non le tocchi >cioè< come (ti) permetti`
- [ ] **BOA3017** · unit `977` · `977-7` [wip_csv] — span `(mang[i::])` -> form `mangi` -> `magni` · edit WIP: [BOA3017.csv#L4278](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L4278) · TSV: [BOA3017.vert.tsv#L4278](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L4278)
  - unit: `tanto (ti) fa pure schifo perché lo (mang[i::])`
- [ ] **BOA3017** · unit `1042` · `1042-2` [wip_csv] — span `parlan` -> form `parlan` -> `parla` · edit WIP: [BOA3017.csv#L4533](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L4533) · TSV: [BOA3017.vert.tsv#L4533](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L4533)
  - unit: `[è vero parlan così]`
- [ ] **BOA3017** · unit `1057` · `1057-2` [wip_csv] — span `l` -> form `l` -> `la` · edit WIP: [BOA3017.csv#L4605](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L4605) · TSV: [BOA3017.vert.tsv#L4605](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L4605)
  - unit: `[una ca]gata l deve (spara') sempre e comun[que xxx]`
- [ ] **BOA3017** · unit `1077` · `1077-8` [wip_csv] — span `(lei)` -> form `lei` -> `lia` · edit WIP: [BOA3017.csv#L4689](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L4689) · TSV: [BOA3017.vert.tsv#L4689](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L4689)
  - unit: `come: quando: (lui) (piglia) (per il) (culo) a (lei) e la fa (incazzare) è uguale`
- [ ] **BOA3017** · unit `1131` · `1131-1` [wip_csv] — span `erobistiche]>?` -> form `erobistiche` -> `erboristiche` · edit WIP: [BOA3017.csv#L4947](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3017.csv#L4947) · TSV: [BOA3017.vert.tsv#L4947](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3017.vert.tsv#L4947)
  - unit: `<sci[enze erobistiche]>?`
- [ ] **BOA3021** · unit `455` · `455-1` [wip_csv] — span `parland[do]` -> form `parlanddo` -> `parlando` · edit WIP: [BOA3021.csv#L2531](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3021.csv#L2531) · TSV: [BOA3021.vert.tsv#L2531](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3021.vert.tsv#L2531)
  - unit: `stavam parland[do]`
- [ ] **BOA3021** · unit `1570` · `1570-17` [wip_csv] — span `scarpre` -> form `scarpre` -> `scarpe` · edit WIP: [BOA3021.csv#L9851](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3021.csv#L9851) · TSV: [BOA3021.vert.tsv#L9851](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3021.vert.tsv#L9851)
  - unit: `ah no era: e: ((ride)) ero io (.) mentre: (.) ((ride)) mi … (18 tok) … con le scarpre`
- [ ] **BOA3021** · unit `1700` · `1700-15` [wip_csv] — span `baccchette` -> form `baccchette` -> `bacchette` · edit WIP: [BOA3021.csv#L10574](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA3021.csv#L10574) · TSV: [BOA3021.vert.tsv#L10574](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA3021.vert.tsv#L10574)
  - unit: `no eh a parte que~ poi (.) gliel~ le abbiamo trovate lì … (18 tok) … baccchette così no,`
- [ ] **BOC1001** · unit `36` · `36-0` [wip_csv] — span `e::hm::e` -> form `ehme` -> `ehm` · edit WIP: [BOC1001.csv#L329](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOC1001.csv#L329) · TSV: [BOC1001.vert.tsv#L329](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOC1001.vert.tsv#L329)
  - unit: `e::hm::e così po~ poté riprendere la sua attività, prima e:::h di creazione della biblioteca,`
- [ ] **BOC1005** · unit `389` · `389-16` [wip_csv] — span `passi` -> form `passi` -> `passare` · edit WIP: [BOC1005.csv#L3540](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOC1005.csv#L3540) · TSV: [BOC1005.vert.tsv#L3540](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOC1005.vert.tsv#L3540)
  - unit: `[avvi]ene poi anche oggi [eh, nel senso che] i laboratori lin[guistici sono] … (39 tok) … lavoro più individuale,`
- [ ] **BOC1008** · unit `139` · `139-6` [wip_csv] — span `ananchored` -> form `ananchored` -> `unanchored` · edit WIP: [BOC1008.csv#L1741](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOC1008.csv#L1741) · TSV: [BOC1008.vert.tsv#L1741](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOC1008.vert.tsv#L1741)
  - unit: `invece abbiamo visto come il brand-new ananchored che è quello è è un elemento ex novo`
- [ ] **BOD1005** · unit `114` · `114-22` [wip_csv] — span `xxxnari,` -> form `xxxnari` -> `xnari` · edit WIP: [BOD1005.csv#L721](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD1005.csv#L721) · TSV: [BOD1005.vert.tsv#L721](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD1005.vert.tsv#L721)
  - unit: `durante la lezione. questo non lo scrivo >va bene< esistono almeno due … (23 tok) … di due xxxnari,`
- [ ] **BOD1005** · unit `194` · `194-1` [wip_csv] — span `esitono` -> form `esitono` -> `esistono` · edit WIP: [BOD1005.csv#L1198](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD1005.csv#L1198) · TSV: [BOD1005.vert.tsv#L1198](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD1005.vert.tsv#L1198)
  - unit: `e esitono esa~ esistono al massimo due studenti`
- [ ] **BOD1005** · unit `304` · `304-4` [wip_csv] — span `compelssa` -> form `compelssa` -> `complessa` · edit WIP: [BOD1005.csv#L2005](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD1005.csv#L2005) · TSV: [BOD1005.vert.tsv#L2005](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD1005.vert.tsv#L2005)
  - unit: `la costruzione linguistica più compelssa`
- [ ] **BOD1005** · unit `774` · `774-4` [wip_csv] — span `axx` -> form `axx` -> `ax` · edit WIP: [BOD1005.csv#L5560](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD1005.csv#L5560) · TSV: [BOD1005.vert.tsv#L5560](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD1005.vert.tsv#L5560)
  - unit: `eh per esempio l' axx seguente.`
- [ ] **BOD1005** · unit `940` · `940-9` [wip_csv] — span `no` -> form `no` -> `not` · edit WIP: [BOD1005.csv#L6825](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD1005.csv#L6825) · TSV: [BOD1005.vert.tsv#L6825](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD1005.vert.tsv#L6825)
  - unit: `come con le forze logiche le forze logiche riguardano no end e o.`
- [ ] **BOD1005** · unit `940` · `940-10` [wip_csv] — span `end` -> form `end` -> `and` · edit WIP: [BOD1005.csv#L6826](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD1005.csv#L6826) · TSV: [BOD1005.vert.tsv#L6826](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD1005.vert.tsv#L6826)
  - unit: `come con le forze logiche le forze logiche riguardano no end e o.`
- [ ] **BOD1005** · unit `991` · `991-1` [wip_csv] — span `end` -> form `end` -> `and` · edit WIP: [BOD1005.csv#L7115](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD1005.csv#L7115) · TSV: [BOD1005.vert.tsv#L7115](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD1005.vert.tsv#L7115)
  - unit: `not end or.`
- [ ] **BOD1005** · unit `1056` · `1056-24` [wip_csv] — span `end` -> form `end` -> `and` · edit WIP: [BOD1005.csv#L7659](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD1005.csv#L7659) · TSV: [BOD1005.vert.tsv#L7659](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD1005.vert.tsv#L7659)
  - unit: `e::h sugli atomi me ne sono quasi liberata perché io ho gli … (29 tok) … o va bene?`
- [ ] **BOD1011** · unit `843` · `843-1` [wip_csv] — span `welth` -> form `welth` -> `wealth` · edit WIP: [BOD1011.csv#L7197](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD1011.csv#L7197) · TSV: [BOD1011.vert.tsv#L7197](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD1011.vert.tsv#L7197)
  - unit: `bride welth`
- [ ] **BOD1011** · unit `1241` · `1241-3` [wip_csv] — span `m:marito,` -> form `mmarito` -> `marito` · edit WIP: [BOD1011.csv#L10069](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD1011.csv#L10069) · TSV: [BOD1011.vert.tsv#L10069](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD1011.vert.tsv#L10069)
  - unit: `di un possibile m:marito, o di una possibile moglie,`
- [ ] **BOD1011** · unit `1662` · `1662-1` [wip_csv] — span `raggazzi` -> form `raggazzi` -> `ragazzi` · edit WIP: [BOD1011.csv#L13219](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD1011.csv#L13219) · TSV: [BOD1011.vert.tsv#L13219](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD1011.vert.tsv#L13219)
  - unit: `bene raggazzi ci vediamo (.) mercoledì.`
- [ ] **BOD2005** · unit `314` · `314-10` [wip_csv] — span `coinqili[ni::]` -> form `coinqilini` -> `coinquilini` · edit WIP: [BOD2005.csv#L2441](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD2005.csv#L2441) · TSV: [BOD2005.vert.tsv#L2441](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD2005.vert.tsv#L2441)
  - unit: `ogni gio:rno a partire dai commercianti e a finire ai coinqili[ni::]`
- [ ] **BOD2007** · unit `17` · `17-3` [wip_csv] — span `grande::[o:]` -> form `grandeo` -> `grande` · edit WIP: [BOD2007.csv#L81](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD2007.csv#L81) · TSV: [BOD2007.vert.tsv#L81](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD2007.vert.tsv#L81)
  - unit: `è una casa grande::[o:]`
- [ ] **BOD2009** · unit `189` · `189-4` [wip_csv] — span `ca[xx]` -> form `caxx` -> `cax` · edit WIP: [BOD2009.csv#L1676](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD2009.csv#L1676) · TSV: [BOD2009.vert.tsv#L1676](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD2009.vert.tsv#L1676)
  - unit: `ho portato via la ca[xx]`
- [ ] **BOD2009** · unit `288` · `288-16` [wip_csv] — span `risentono°[é` -> form `risentonoé` -> `risentono` · edit WIP: [BOD2009.csv#L2376](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD2009.csv#L2376) · TSV: [BOD2009.vert.tsv#L2376](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD2009.vert.tsv#L2376)
  - unit: `°non è che si risentono loro continuano a farl[o se ne fregano] … (22 tok) … non dicessi nien~]`
- [ ] **BOD2018** · unit `23` · `23-13` [wip_csv] — span `dalle` -> form `dalle` -> `delle` · edit WIP: [BOD2018.csv#L186](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD2018.csv#L186) · TSV: [BOD2018.vert.tsv#L186](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD2018.vert.tsv#L186)
  - unit: `fino a:: mh trent' anni fa: io non lo so ma ho visto dalle foto,`
- [ ] **BOD2018** · unit `81` · `81-9` [wip_csv] — span `quaranti` -> form `quaranti` -> `quaranta` · edit WIP: [BOD2018.csv#L872](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD2018.csv#L872) · TSV: [BOD2018.vert.tsv#L872](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD2018.vert.tsv#L872)
  - unit: `[sì:]: ce ne sono pochi:: e passano tipo ogni quaranti minuti, ogni … (25 tok) … spostarsi in autobus.`
- [ ] **BOD2018** · unit `194` · `194-12` [wip_csv] — span `da` -> form `da` -> `de` · edit WIP: [BOD2018.csv#L2218](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOD2018.csv#L2218) · TSV: [BOD2018.vert.tsv#L2218](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOD2018.vert.tsv#L2218)
  - unit: `[sì] sì ma anch' io:: però era proprio l' esigenza [de sta … (17 tok) … in dei momenti]`
- [ ] **TOA1006** · unit `261` · `261-1` [wip_csv] — span `rappresentaizoni` -> form `rappresentaizoni` -> `rappresentazioni` · edit WIP: [TOA1006.csv#L1668](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOA1006.csv#L1668) · TSV: [TOA1006.vert.tsv#L1668](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOA1006.vert.tsv#L1668)
  - unit: `le rappresentaizoni popolari`
- [ ] **TOA3006** · unit `82` · `82-10` [wip_csv] — span `haii:` -> form `haii` -> `hai` · edit WIP: [TOA3006.csv#L832](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOA3006.csv#L832) · TSV: [TOA3006.vert.tsv#L832](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOA3006.vert.tsv#L832)
  - unit: `[però poi c' hai i ventitré di mu:]sica:: e::::h c' haii: quei … (26 tok) … ti stroncano e:::`
- [ ] **TOA3008** · unit `714` · `714-6` [wip_csv] — span `xxismi:],` -> form `xxismi` -> `xismi` · edit WIP: [TOA3008.csv#L4910](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOA3008.csv#L4910) · TSV: [TOA3008.vert.tsv#L4910](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOA3008.vert.tsv#L4910)
  - unit: `che i giovani si abbandonano a:[i xxismi:],`
- [ ] **TOA3008** · unit `960` · `960-1` [wip_csv] — span `xxcci` -> form `xxcci` -> `xcci` · edit WIP: [TOA3008.csv#L6322](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOA3008.csv#L6322) · TSV: [TOA3008.vert.tsv#L6322](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOA3008.vert.tsv#L6322)
  - unit: `[il xxcci i]l x[x]`
- [ ] **TOA3008** · unit `961` · `961-1` [wip_csv] — span `xxcci].` -> form `xxcci` -> `xcci` · edit WIP: [TOA3008.csv#L6326](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOA3008.csv#L6326) · TSV: [TOA3008.vert.tsv#L6326](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOA3008.vert.tsv#L6326)
  - unit: `[il xxcci].`
- [ ] **TOD1005** · unit `765` · `765-0` [wip_csv] — span `ricodiamoci` -> form `ricodiamoci` -> `ricordiamoci` · edit WIP: [TOD1005.csv#L4737](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005.csv#L4737) · TSV: [TOD1005.vert.tsv#L4737](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005.vert.tsv#L4737)
  - unit: `ricodiamoci q:uesta,`
- [ ] **TOD1005** · unit `782` · `782-7` [wip_csv] — span `liguistica` -> form `liguistica` -> `linguistica` · edit WIP: [TOD1005.csv#L4825](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005.csv#L4825) · TSV: [TOD1005.vert.tsv#L4825](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005.vert.tsv#L4825)
  - unit: `limitato nello spazio. cioè u:~ una varietà liguistica circoscritta,`
- [ ] **TOD1005** · unit `1443` · `1443-8` [wip_csv] — span `uffiiali` -> form `uffiiali` -> `ufficiali` · edit WIP: [TOD1005.csv#L8521](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005.csv#L8521) · TSV: [TOD1005.vert.tsv#L8521](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005.vert.tsv#L8521)
  - unit: `>che ha l' arabo fra le sue lingue uffiiali dove<,`
- [ ] **TOD1005bis** · unit `11` · `11-3` [wip_csv] — span `richierebbe` -> form `richierebbe` -> `richiederebbe` · edit WIP: [TOD1005bis.csv#L76](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L76) · TSV: [TOD1005bis.vert.tsv#L76](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L76)
  - unit: `ovviamente questo non richierebbe un lavoro (.) infinito,`
- [ ] **TOD1005bis** · unit `17` · `17-3` [wip_csv] — span `ochhiata` -> form `ochhiata` -> `occhiata` · edit WIP: [TOD1005bis.csv#L123](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L123) · TSV: [TOD1005bis.vert.tsv#L123](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L123)
  - unit: `possiamo dare un' ochhiata se volete dire quanto sono,`
- [ ] **TOD1005bis** · unit `233` · `233-7` [wip_csv] — span `meotodo` -> form `meotodo` -> `metodo` · edit WIP: [TOD1005bis.csv#L1468](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L1468) · TSV: [TOD1005bis.vert.tsv#L1468](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L1468)
  - unit: `si applica quello che si chiama il meotodo comparativo,`
- [ ] **TOD1005bis** · unit `240` · `240-8` [wip_csv] — span `indo` -> form `indo` -> `indoeuropeo` · edit WIP: [TOD1005bis.csv#L1545](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L1545) · TSV: [TOD1005bis.vert.tsv#L1545](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L1545)
  - unit: `andando indietro indietro indietro proviamo a ricostruire questo indo quindi la domanda è`
- [ ] **TOD1005bis** · unit `333` · `333-2` [wip_csv] — span `seicento,` -> form `seicento` -> `seicentodieci` · edit WIP: [TOD1005bis.csv#L2116](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L2116) · TSV: [TOD1005bis.vert.tsv#L2116](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L2116)
  - unit: `prima sura, seicento,`
- [ ] **TOD1005bis** · unit `336` · `336-3` [wip_csv] — span `caledario` -> form `caledario` -> `calendario` · edit WIP: [TOD1005bis.csv#L2123](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L2123) · TSV: [TOD1005bis.vert.tsv#L2123](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L2123)
  - unit: `dopo cristo nel caledario`
- [ ] **TOD1005bis** · unit `436` · `436-7` [wip_csv] — span `albibocche` -> form `albibocche` -> `albicocche` · edit WIP: [TOD1005bis.csv#L2894](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L2894) · TSV: [TOD1005bis.vert.tsv#L2894](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L2894)
  - unit: `sì dillo. ta~ al massimo se dici albibocche dico no (albicocche) no`
- [ ] **TOD1005bis** · unit `516` · `516-11` [wip_csv] — span `napolentano` -> form `napolentano` -> `napoletano` · edit WIP: [TOD1005bis.csv#L3488](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L3488) · TSV: [TOD1005bis.vert.tsv#L3488](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L3488)
  - unit: `e se qualcuno scrive su un muro ah matteo è: un napolentano`
- [ ] **TOD1005bis** · unit `518` · `518-8` [wip_csv] — span `napolentano.` -> form `napolentano` -> `napoletano` · edit WIP: [TOD1005bis.csv#L3504](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L3504) · TSV: [TOD1005bis.vert.tsv#L3504](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L3504)
  - unit: `e dicono a:h qua c' era matteo il napolentano. e invece no.`
- [ ] **TOD1005bis** · unit `571` · `571-15` [wip_csv] — span `tempoa` -> form `tempoa` -> `tempo` · edit WIP: [TOD1005bis.csv#L3920](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L3920) · TSV: [TOD1005bis.vert.tsv#L3920](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L3920)
  - unit: `seconda metà dell' ottavo secolo avanti cristo quindi stiamo parlando >sempre< di … (17 tok) … di tempoa fa.`
- [ ] **TOD1005bis** · unit `662` · `662-0` [wip_csv] — span `oaky,` -> form `oaky` -> `okay` · edit WIP: [TOD1005bis.csv#L4352](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L4352) · TSV: [TOD1005bis.vert.tsv#L4352](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L4352)
  - unit: `oaky,`
- [ ] **TOD1005bis** · unit `680` · `680-1` [wip_csv] — span `ricchì` -> form `ricchì` -> `ricchi` · edit WIP: [TOD1005bis.csv#L4428](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L4428) · TSV: [TOD1005bis.vert.tsv#L4428](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L4428)
  - unit: `così ricchì benest:anti quando i romani arrivano:`
- [ ] **TOD1005bis** · unit `722` · `722-2` [wip_csv] — span `un` -> form `un` -> `una` · edit WIP: [TOD1005bis.csv#L4686](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L4686) · TSV: [TOD1005bis.vert.tsv#L4686](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L4686)
  - unit: `ci sono un sarei di parole, è una delle radici per indicare che cosa?`
- [ ] **TOD1005bis** · unit `722` · `722-3` [wip_csv] — span `sarei` -> form `sarei` -> `serie` · edit WIP: [TOD1005bis.csv#L4687](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L4687) · TSV: [TOD1005bis.vert.tsv#L4687](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L4687)
  - unit: `ci sono un sarei di parole, è una delle radici per indicare che cosa?`
- [ ] **TOD1005bis** · unit `727` · `727-7` [wip_csv] — span `i:::il` -> form `iil` -> `il` · edit WIP: [TOD1005bis.csv#L4719](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L4719) · TSV: [TOD1005bis.vert.tsv#L4719](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L4719)
  - unit: `quindi c' è xxx quindi c' è::: i:::il il (xxx) il latte`
- [ ] **TOD1005bis** · unit `762` · `762-0` [wip_csv] — span `li` -> form `li` -> `glielo` · edit WIP: [TOD1005bis.csv#L4989](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L4989) · TSV: [TOD1005bis.vert.tsv#L4989](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L4989)
  - unit: `li compravano i copti. tutti gli compravano st' incenso`
- [ ] **TOD1005bis** · unit `795` · `795-16` [wip_csv] — span `parlat:` -> form `parlat` -> `parlate` · edit WIP: [TOD1005bis.csv#L5222](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L5222) · TSV: [TOD1005bis.vert.tsv#L5222](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L5222)
  - unit: `si s:i si parla (.) amarico che è una delle poche lingue … (22 tok) … numeri consistenti comunque`
- [ ] **TOD1005bis** · unit `797` · `797-7` [wip_csv] — span `discen` -> form `discen` -> `discendente` · edit WIP: [TOD1005bis.csv#L5246](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L5246) · TSV: [TOD1005bis.vert.tsv#L5246](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L5246)
  - unit: `in nel nel suo alfabeto che è un discen antico discendente discendente … (18 tok) … questo alfabeto qua.`
- [ ] **TOD1005bis** · unit `798` · `798-0` [wip_csv] — span `°vabè°` -> form `vabè` -> `vabbè` · edit WIP: [TOD1005bis.csv#L5256](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L5256) · TSV: [TOD1005bis.vert.tsv#L5256](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L5256)
  - unit: `°vabè°`
- [ ] **TOD1005bis** · unit `829` · `829-3` [wip_csv] — span `iscri` -> form `iscri` -> `iscrizioni` · edit WIP: [TOD1005bis.csv#L5432](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L5432) · TSV: [TOD1005bis.vert.tsv#L5432](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L5432)
  - unit: `alcune di queste iscri`
- [ ] **TOD1005bis** · unit `831` · `831-4` [wip_csv] — span `archeologici` -> form `archeologici` -> `archeologi` · edit WIP: [TOD1005bis.csv#L5448](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L5448) · TSV: [TOD1005bis.vert.tsv#L5448](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L5448)
  - unit: `e per comodità gli archeologici hanno detto vabbé t~ tutto quello che … (17 tok) … nord de~ de~`
- [ ] **TOD1005bis** · unit `832` · `832-7` [wip_csv] — span `le` -> form `le` -> `lo` · edit WIP: [TOD1005bis.csv#L5468](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L5468) · TSV: [TOD1005bis.vert.tsv#L5468](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L5468)
  - unit: `di di quelli che sono oggi sono le yemen e l' oman lo chiamiamo nordarabico.`
- [ ] **TOD1005bis** · unit `906` · `906-5` [wip_csv] — span `e,` -> form `e` -> `è` · edit WIP: [TOD1005bis.csv#L6009](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L6009) · TSV: [TOD1005bis.vert.tsv#L6009](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L6009)
  - unit: `la storia della lingua araba e,`
- [ ] **TOD1005bis** · unit `936` · `936-0` [wip_csv] — span `neghev` -> form `neghev` -> `negev` · edit WIP: [TOD1005bis.csv#L6204](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L6204) · TSV: [TOD1005bis.vert.tsv#L6204](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L6204)
  - unit: `neghev (is~ deserto) israeliano e nord dell' arabia saudita,`
- [ ] **TOD1005bis** · unit `945` · `945-8` [wip_csv] — span `<safaritico>,` -> form `safaritico` -> `safaitico` · edit WIP: [TOD1005bis.csv#L6269](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L6269) · TSV: [TOD1005bis.vert.tsv#L6269](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L6269)
  - unit: `c' è una lingua che hanno chiamato safa~ <safaritico>,`
- [ ] **TOD1005bis** · unit `985` · `985-3` [wip_csv] — span `è` -> form `è` -> `é` · edit WIP: [TOD1005bis.csv#L6540](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L6540) · TSV: [TOD1005bis.vert.tsv#L6540](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L6540)
  - unit: `ma ce n' è una molto pù vecchia che è stata trovata,`
- [ ] **TOD1005bis** · unit `985` · `985-6` [wip_csv] — span `pù` -> form `pù` -> `più` · edit WIP: [TOD1005bis.csv#L6543](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L6543) · TSV: [TOD1005bis.vert.tsv#L6543](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L6543)
  - unit: `ma ce n' è una molto pù vecchia che è stata trovata,`
- [ ] **TOD1005bis** · unit `988` · `988-1` [wip_csv] — span `ques:::°>` -> form `ques` -> `questa` · edit WIP: [TOD1005bis.csv#L6563](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L6563) · TSV: [TOD1005bis.vert.tsv#L6563](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L6563)
  - unit: `<°di ques:::°>`
- [ ] **TOD1005bis** · unit `994` · `994-12` [wip_csv] — span `iscri` -> form `iscri` -> `iscrizione` · edit WIP: [TOD1005bis.csv#L6605](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L6605) · TSV: [TOD1005bis.vert.tsv#L6605](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L6605)
  - unit: `io non ho >adesso< la slide di questa. però c' è un' … (20 tok) … a wadi sirhan`
- [ ] **TOD1005bis** · unit `1012` · `1012-2` [wip_csv] — span `ingua` -> form `ingua` -> `lingua` · edit WIP: [TOD1005bis.csv#L6730](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L6730) · TSV: [TOD1005bis.vert.tsv#L6730](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L6730)
  - unit: `in questa ingua safaitica che alcuni dicono non tutti ma alcuni dicono,`
- [ ] **TOD1005bis** · unit `1110` · `1110-2` [wip_csv] — span `semra` -> form `semra` -> `sembra` · edit WIP: [TOD1005bis.csv#L7300](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L7300) · TSV: [TOD1005bis.vert.tsv#L7300](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L7300)
  - unit: `che abbiamo semra che parlassero una lingua,`
- [ ] **TOD1005bis** · unit `1141` · `1141-0` [wip_csv] — span `sel` -> form `sel` -> `nel` · edit WIP: [TOD1005bis.csv#L7488](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L7488) · TSV: [TOD1005bis.vert.tsv#L7488](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L7488)
  - unit: `sel setti~ sesto settimo secolo questi li troviamo,`
- [ ] **TOD1005bis** · unit `1146` · `1146-11` [wip_csv] — span `andata` -> form `andata` -> `andati` · edit WIP: [TOD1005bis.csv#L7533](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1005bis.csv#L7533) · TSV: [TOD1005bis.vert.tsv#L7533](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1005bis.vert.tsv#L7533)
  - unit: `perché non c' erano più sassi su cui scrivere e sono andata al sud.`
- [ ] **TOD1008** · unit `619` · `619-0` [wip_csv] — span `retrival` -> form `retrival` -> `retrieval` · edit WIP: [TOD1008.csv#L3560](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1008.csv#L3560) · TSV: [TOD1008.vert.tsv#L3560](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1008.vert.tsv#L3560)
  - unit: `retrival practice,`
- [ ] **TOD1008** · unit `1483` · `1483-2` [wip_csv] — span `destignati` -> form `destignati` -> `destinati` · edit WIP: [TOD1008.csv#L8585](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1008.csv#L8585) · TSV: [TOD1008.vert.tsv#L8585](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1008.vert.tsv#L8585)
  - unit: `i manoscritti destignati alla pubblicazione`
- [ ] **TOD1016** · unit `26` · `26-4` [wip_csv] — span `xxxxare` -> form `xxxxare` -> `xare` · edit WIP: [TOD1016.csv#L165](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L165) · TSV: [TOD1016.vert.tsv#L165](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L165)
  - unit: `sì mi ha detto xxxxare mh mh mh`
- [ ] **TOD1016** · unit `27` · `27-5` [wip_csv] — span `xxxxxare` -> form `xxxxxare` -> `xare` · edit WIP: [TOD1016.csv#L174](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L174) · TSV: [TOD1016.vert.tsv#L174](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L174)
  - unit: `sì sì però è vero. xxxxxare`
- [ ] **TOD1016** · unit `426` · `426-4` [wip_csv] — span `scirverà` -> form `scirverà` -> `scriverà` · edit WIP: [TOD1016.csv#L3281](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L3281) · TSV: [TOD1016.vert.tsv#L3281](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L3281)
  - unit: `e un' altra ne scirverà dopo`
- [ ] **TOD1016** · unit `427` · `427-9` [wip_csv] — span `tute,` -> form `tute` -> `tutte` · edit WIP: [TOD1016.csv#L3292](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L3292) · TSV: [TOD1016.vert.tsv#L3292](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L3292)
  - unit: `quella che ho citato ieri (.) e::h così fan tute,`
- [ ] **TOD1016** · unit `467` · `467-5` [wip_csv] — span `scelt` -> form `scelt` -> `scelta` · edit WIP: [TOD1016.csv#L3589](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L3589) · TSV: [TOD1016.vert.tsv#L3589](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L3589)
  - unit: `qualità del verso per la scelt delle:: ri::me delle paro::le eccetera,`
- [ ] **TOD1016** · unit `571` · `571-17` [wip_csv] — span `altir` -> form `altir` -> `altri` · edit WIP: [TOD1016.csv#L4335](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L4335) · TSV: [TOD1016.vert.tsv#L4335](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L4335)
  - unit: `e poi un' altra aria in cui: dà disposizioni metà di (.) … (21 tok) … vadan là ma`
- [ ] **TOD1016** · unit `589` · `589-10` [wip_csv] — span `dell` -> form `dell` -> `dell'` · edit WIP: [TOD1016.csv#L4489](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L4489) · TSV: [TOD1016.vert.tsv#L4489](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L4489)
  - unit: `e proprio c' è questa idea del non avere tempo dell dell' andar di fretta`
- [ ] **TOD1016** · unit `656` · `656-10` [wip_csv] — span `smepre` -> form `smepre` -> `sempre` · edit WIP: [TOD1016.csv#L5001](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L5001) · TSV: [TOD1016.vert.tsv#L5001](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L5001)
  - unit: `ah. don giovanni naturalmente voce di basso quindi c' è smepre quella:`
- [ ] **TOD1016** · unit `657` · `657-9` [wip_csv] — span `stavolgevo` -> form `stavolgevo` -> `stravolgevo` · edit WIP: [TOD1016.csv#L5012](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L5012) · TSV: [TOD1016.vert.tsv#L5012](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L5012)
  - unit: `anche quella connotazione che io adesso vi: s~ vi stavolgevo lie~ lievemente … (17 tok) … rimane identico alla::`
- [ ] **TOD1016** · unit `719` · `719-4` [wip_csv] — span `simultaneamenrte` -> form `simultaneamenrte` -> `simultaneamente` · edit WIP: [TOD1016.csv#L5468](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L5468) · TSV: [TOD1016.vert.tsv#L5468](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L5468)
  - unit: `e le fa suonare simultaneamenrte proprio come si usava`
- [ ] **TOD1016** · unit `727` · `727-2` [wip_csv] — span `spvrapposizione` -> form `spvrapposizione` -> `sovrapposizione` · edit WIP: [TOD1016.csv#L5518](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L5518) · TSV: [TOD1016.vert.tsv#L5518](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L5518)
  - unit: `quella tipica spvrapposizione anche acustica che mozart`
- [ ] **TOD1016** · unit `748` · `748-15` [wip_csv] — span `andarti` -> form `andarti` -> `andati` · edit WIP: [TOD1016.csv#L5695](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L5695) · TSV: [TOD1016.vert.tsv#L5695](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L5695)
  - unit: `se trovi in piazza qualche ragazza teco ancor quella cerca menar e … (19 tok) … di seguito ((legge))`
- [ ] **TOD1016** · unit `757` · `757-1` [wip_csv] — span `alun` -> form `alun` -> `alcun` · edit WIP: [TOD1016.csv#L5814](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L5814) · TSV: [TOD1016.vert.tsv#L5814](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L5814)
  - unit: `senza alun ordine d~ la danza sia ((legge))`
- [ ] **TOD1016** · unit `761` · `761-14` [wip_csv] — span `d:vi` -> form `dvi` -> `devi` · edit WIP: [TOD1016.csv#L5861](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L5861) · TSV: [TOD1016.vert.tsv#L5861](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L5861)
  - unit: `d' una decina devi aumentar, d' una decina devi aumentar devi aumentar … (19 tok) … devi aumentar. ((legge))`
- [ ] **TOD1016** · unit `780` · `780-5` [wip_csv] — span `ocompletare` -> form `ocompletare` -> `completare` · edit WIP: [TOD1016.csv#L5969](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L5969) · TSV: [TOD1016.vert.tsv#L5969](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L5969)
  - unit: `che mi danno modo di ocompletare la melodia`
- [ ] **TOD1016** · unit `877` · `877-7` [wip_csv] — span `di` -> form `di` -> `si` · edit WIP: [TOD1016.csv#L6640](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L6640) · TSV: [TOD1016.vert.tsv#L6640](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L6640)
  - unit: `e don giovanni è uno che quando di mette in testa un' idea non molla.`
- [ ] **TOD1016** · unit `901` · `901-13` [wip_csv] — span `scivolamente` -> form `scivolamente` -> `scivolamento` · edit WIP: [TOD1016.csv#L6814](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L6814) · TSV: [TOD1016.vert.tsv#L6814](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L6814)
  - unit: `no: >voi non ce l' avete ma vi voglio solo far sentire … (17 tok) … sono pochi secondi<`
- [ ] **TOD1016** · unit `908` · `908-12` [wip_csv] — span `psicologie` -> form `psicologie` -> `psicologia` · edit WIP: [TOD1016.csv#L6857](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L6857) · TSV: [TOD1016.vert.tsv#L6857](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L6857)
  - unit: `qui: siamo mh di fronte a un caso particolare proprio legato alla psicologie di questo`
- [ ] **TOD1016** · unit `1000` · `1000-8` [wip_csv] — span `arrivaimo` -> form `arrivaimo` -> `arriviamo` · edit WIP: [TOD1016.csv#L7565](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L7565) · TSV: [TOD1016.vert.tsv#L7565](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L7565)
  - unit: `dalla sua pace la mia dipende vedete che arrivaimo a dieci`
- [ ] **TOD1016** · unit `1027` · `1027-5` [wip_csv] — span `esemio` -> form `esemio` -> `esempio` · edit WIP: [TOD1016.csv#L7799](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L7799) · TSV: [TOD1016.vert.tsv#L7799](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L7799)
  - unit: `questa qua è proprio l' esemio di un' aria`
- [ ] **TOD1016** · unit `1029` · `1029-8` [wip_csv] — span `inveche` -> form `inveche` -> `invece` · edit WIP: [TOD1016.csv#L7817](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L7817) · TSV: [TOD1016.vert.tsv#L7817](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L7817)
  - unit: `sentiamola subito dunque don ottavio è una voce inveche più chiara,`
- [ ] **TOD1016** · unit `1050` · `1050-5` [wip_csv] — span `istabile` -> form `istabile` -> `instabile` · edit WIP: [TOD1016.csv#L7935](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L7935) · TSV: [TOD1016.vert.tsv#L7935](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L7935)
  - unit: `quindi di una melodia continuamente istabile (.) eh?`
- [ ] **TOD1016** · unit `1128` · `1128-3` [wip_csv] — span `po` -> form `po` -> `poi` · edit WIP: [TOD1016.csv#L8582](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L8582) · TSV: [TOD1016.vert.tsv#L8582](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L8582)
  - unit: `mo::: ((canta)) e po so~`
- [ ] **TOD1016** · unit `1232` · `1232-0` [wip_csv] — span `intelletutale` -> form `intelletutale` -> `intellettuale` · edit WIP: [TOD1016.csv#L9332](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L9332) · TSV: [TOD1016.vert.tsv#L9332](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L9332)
  - unit: `intelletutale`
- [ ] **TOD1016** · unit `1251` · `1251-3` [wip_csv] — span `semrpe.°` -> form `semrpe` -> `sempre` · edit WIP: [TOD1016.csv#L9524](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L9524) · TSV: [TOD1016.vert.tsv#L9524](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L9524)
  - unit: `°lo:: lo ripeto semrpe.°`
- [ ] **TOD1016** · unit `1293` · `1293-3` [wip_csv] — span `accompagnamente` -> form `accompagnamente` -> `accompagnamento` · edit WIP: [TOD1016.csv#L9833](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L9833) · TSV: [TOD1016.vert.tsv#L9833](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L9833)
  - unit: `viene espresso dall' accompagnamente e lui invece canta`
- [ ] **TOD1016** · unit `1324` · `1324-15` [wip_csv] — span `alra` -> form `alra` -> `altra` · edit WIP: [TOD1016.csv#L10070](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L10070) · TSV: [TOD1016.vert.tsv#L10070](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L10070)
  - unit: `>questo in realtà è un quindi è un quinto. ma non può … (17 tok) … dall' alra parte<,`
- [ ] **TOD1016** · unit `1353` · `1353-13` [wip_csv] — span `fare` -> form `fare` -> `fate` · edit WIP: [TOD1016.csv#L10343](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L10343) · TSV: [TOD1016.vert.tsv#L10343](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L10343)
  - unit: `poi ci sono le scale cromatiche le scale cromatiche sono quelle dove voi fare tutti:`
- [ ] **TOD1016** · unit `1369` · `1369-5` [wip_csv] — span `panofo::rte` -> form `panoforte` -> `pianoforte` · edit WIP: [TOD1016.csv#L10449](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L10449) · TSV: [TOD1016.vert.tsv#L10449](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L10449)
  - unit: `quando:: l' accordatore prova il panofo::rte o voi vi volete scaldare le … (28 tok) … vedete che questo`
- [ ] **TOD1016** · unit `1380` · `1380-2` [wip_csv] — span `didici` -> form `didici` -> `dodici` · edit WIP: [TOD1016.csv#L10523](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L10523) · TSV: [TOD1016.vert.tsv#L10523](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L10523)
  - unit: `usa questi didici suoni (.) alla pari (.) tutti insieme.`
- [ ] **TOD1016** · unit `1402` · `1402-5` [wip_csv] — span `imbroglaito` -> form `imbroglaito` -> `imbrogliato` · edit WIP: [TOD1016.csv#L10715](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L10715) · TSV: [TOD1016.vert.tsv#L10715](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L10715)
  - unit: `m::::h non so se ho imbroglaito ancora di più le carte o mi sono spiega:ta`
- [ ] **TOD1016** · unit `1411` · `1411-10` [wip_csv] — span `chioederò` -> form `chioederò` -> `chiederò` · edit WIP: [TOD1016.csv#L10792](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/TOD1016.csv#L10792) · TSV: [TOD1016.vert.tsv#L10792](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/TOD1016.vert.tsv#L10792)
  - unit: `che vi ripeto non sono programma d' esame non vi chioederò mai … (19 tok) … né un' armonia,`

## Spot-check sample of auto-applied edits

Full auto-applied log: [applied-recap.md](file:///Users/ludovica/Documents/KIParla/lemmatization-project/patches/KIP/applied-recap.md)

### Added tokens (185)
Top patterns: 169× add (linguistic), 9× add (shortpause), 6× add (unknown), 1× add (nonverbalbehavior)

- **BOA1003** · unit `37` · `37-7` — add `uno` (form `uno`, `linguistic`) · WIP: [BOA1003.csv#L274](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1003.csv#L274) · TSV: [BOA1003.vert.tsv#L274](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1003.vert.tsv#L274)
  - before: `[ne scelgo]uno di questi e lo sosti[tuisco],`
  - after: `[ne scelgo] uno di questi e lo sosti[tuisco],`
- **BOA1004** · unit `73` · `73-6` — add `[a]` (form `a`, `linguistic`) · WIP: [BOA1004.csv#L447](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1004.csv#L447) · TSV: [BOA1004.vert.tsv#L447](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1004.vert.tsv#L447)
  - before: `sarà comunque ridotta rispetto[a]quel quel programma.`
  - after: `sarà comunque ridotta rispetto [a] quel quel programma.`
- **BOA1009** · unit `126` · `126-6` — add `i` (form `i`, `linguistic`) · WIP: [BOA1009.csv#L1063](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1009.csv#L1063) · TSV: [BOA1009.vert.tsv#L1063](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1009.vert.tsv#L1063)
  - before: `gialli gi a elle elle i`
  - after: `gialli gi i a elle elle i`
- **BOA1010** · unit `248` · `248-21` — add `gli` (form `gli`, `linguistic`) · WIP: [BOA1010.csv#L1791](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1010.csv#L1791) · TSV: [BOA1010.vert.tsv#L1791](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1010.vert.tsv#L1791)
  - before: `[non è non è] lo [stes]so [dipa]ritmento cioè eh m:h <è tra … (21 tok) … per gli erasmus.`
  - after: `[non è non è] lo [stes]so [dipa]rtimento cioè eh m:h <è tra … (22 tok) … per gli erasmus.`
- **BOA1011** · unit `113` · `113-7` — add `comune` (form `comune`, `linguistic`) · WIP: [BOA1011.csv#L646](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1011.csv#L646) · TSV: [BOA1011.vert.tsv#L646](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1011.vert.tsv#L646)
  - before: `[la parte]comune è xx [xx l' orale].`
  - after: `[la parte] comune è xx [xx l' orale].`

### Deleted / merged tokens (215)
Top patterns: 215× merge/delete token

- **BOA1002** · unit `8` · `8-5` — del `due.` (form `due`) (End=49.308 → `8-4`) · WIP: [BOA1002.csv#L46](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1002.csv#L46) · TSV: [BOA1002.vert.tsv#L46](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1002.vert.tsv#L46)
  - before: `[eh] sì. italiano come elle due.`
  - after: `[eh] sì. italiano come elledue.`
- **BOA1003** · unit `38` · `38-8` — del `due` (form `due`) · WIP: [BOA1003.csv#L287](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1003.csv#L287) · TSV: [BOA1003.vert.tsv#L287](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1003.vert.tsv#L287)
  - before: `[entram]bi riguardano l' italiano per lo studio elle due per lo studio delle [(discipli]ne).`
  - after: `[entram]bi riguardano l' italiano per lo studio elledue per lo studio delle [(discipli]ne).`
- **BOA1004** · unit `12` · `12-7` — del `due]` (form `due`) (overlaps=`0-3(2)` → `12-6` (shifted +4)) · WIP: [BOA1004.csv#L57](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1004.csv#L57) · TSV: [BOA1004.vert.tsv#L57](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1004.vert.tsv#L57)
  - before: `[ho da]to [l' esame di: didattica elle due] in triennale,`
  - after: `[ho da]to [l' esame di: didattica elledue] in triennale,`
- **BOA1005** · unit `48` · `48-7` — del `due.` (form `due`) (End=121.933 → `48-6`) · WIP: [BOA1005.csv#L342](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1005.csv#L342) · TSV: [BOA1005.vert.tsv#L342](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1005.vert.tsv#L342)
  - before: `dall' ita~ dall' inglese all' italiano: elle due.`
  - after: `dall' ita~ dall' inglese all' italiano: elledue.`
- **BOA1007** · unit `4` · `4-11` — del `due.` (form `due`) (End=15.118 → `4-10`) · WIP: [BOA1007.csv#L22](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1007.csv#L22) · TSV: [BOA1007.vert.tsv#L22](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1007.vert.tsv#L22)
  - before: `per i~ per l' esame di didattica: delle lingue italiano elle due.`
  - after: `per i~ per l' esame di didattica: delle lingue italiano elledue.`

### Transcription span/form edits (1562)
Top patterns: 24× `(ha` -> `ha`, 24× `si` -> `sì`, 23× form `xxx` -> `x`, 22× form `@nomepaese` -> `[TOWN_NAME]`

- **BOA1001** · unit `200` · `200-5` — span `dell~` -> `del` · form `dell~` -> `del` · transcription_feats: `Interrupted=Yes|ProsodicLink=Yes` -> `ProsodicLink=Yes` · WIP: [BOA1001.csv#L1373](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1001.csv#L1373) · TSV: [BOA1001.vert.tsv#L1373](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1001.vert.tsv#L1373)
  - before: `e::h il numero di ore:: dell~ m:h [cioè il il] mh lo … (21 tok) … programmazione nei programmi,`
  - after: `e::h il numero di ore:: del m:h [cioè il il] mh lo … (21 tok) … programmazione nei programmi,`
- **BOA1002** · unit `8` · `8-4` — span `elle` -> `elledue.` · form `elle` -> `elledue` · transcription_feats: `_` -> `Intonation=Falling|NormForm=L2`; align: `_` -> `End=49.308` · WIP: [BOA1002.csv#L46](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1002.csv#L46) · TSV: [BOA1002.vert.tsv#L46](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1002.vert.tsv#L46)
  - before: `[eh] sì. italiano come elle due.`
  - after: `[eh] sì. italiano come elledue.`
- **BOA1003** · unit `19` · `19-15` — span `xxxx` -> `serragiotto` · form `xxxx` -> `serragiotto` · type: `unknown` -> `linguistic` · WIP: [BOA1003.csv#L122](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1003.csv#L122) · TSV: [BOA1003.vert.tsv#L122](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1003.vert.tsv#L122)
  - before: `[e: alla] ca' foscari, c' era anche appunto (pao~) pallotti, ([va]goni), >e: infatti alcuni< e xxxx`
  - after: `[e: alla] ca' foscari, c' era anche appunto (pao~) pallotti, ([va]goni), >e: infatti alcuni< e serragiotto`
- **BOA1004** · unit `12` · `12-6` — span `elle` -> `elledue]` · form `elle` -> `elledue` · transcription_feats: `_` -> `NormForm=L2`; overlaps: `0-4(2)` -> `0-7(2)` · WIP: [BOA1004.csv#L57](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1004.csv#L57) · TSV: [BOA1004.vert.tsv#L57](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1004.vert.tsv#L57)
  - before: `[ho da]to [l' esame di: didattica elle due] in triennale,`
  - after: `[ho da]to [l' esame di: didattica elledue] in triennale,`
- **BOA1005** · unit `48` · `48-6` — span `elle` -> `elledue.` · form `elle` -> `elledue` · transcription_feats: `_` -> `Intonation=Falling|NormForm=L2`; align: `_` -> `End=121.933` · WIP: [BOA1005.csv#L342](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1005.csv#L342) · TSV: [BOA1005.vert.tsv#L342](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1005.vert.tsv#L342)
  - before: `dall' ita~ dall' inglese all' italiano: elle due.`
  - after: `dall' ita~ dall' inglese all' italiano: elledue.`

### Variation / NormForm / feature edits (1856)
Top patterns: 732× code_variation: `_` -> `Dialect=Yes`, 282× code_variation: `_` -> `Language=eng`, 100× code_variation: `_` -> `Language=lat`, 28× code_variation: `_` -> `Language=spa`

- **BOA1001** · unit `67` · `67-5` — `c'`: transcription_feats: `Truncated=Yes` -> `_` · space_after: `_` -> `SpaceAfter=No` · WIP: [BOA1001.csv#L450](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1001.csv#L450) · TSV: [BOA1001.vert.tsv#L450](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1001.vert.tsv#L450)
- **BOA1005** · unit `83` · `83-8` — `second`: code_variation: `_` -> `Language=eng` · WIP: [BOA1005.csv#L583](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1005.csv#L583) · TSV: [BOA1005.vert.tsv#L583](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1005.vert.tsv#L583)
- **BOA1006** · unit `83` · `83-12` — `benedict`: code_variation: `_` -> `Language=eng` · WIP: [BOA1006.csv#L672](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1006.csv#L672) · TSV: [BOA1006.vert.tsv#L672](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1006.vert.tsv#L672)
- **BOA1009** · unit `4` · `4-3` — `child`: code_variation: `_` -> `Language=eng` · WIP: [BOA1009.csv#L43](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1009.csv#L43) · TSV: [BOA1009.vert.tsv#L43](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1009.vert.tsv#L43)
- **BOA1010** · unit `217` · `217-10` — `of`: code_variation: `_` -> `Language=eng` · WIP: [BOA1010.csv#L1480](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1010.csv#L1480) · TSV: [BOA1010.vert.tsv#L1480](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1010.vert.tsv#L1480)

### Refreshed positional columns (302)
Top patterns: 137× overlaps, 66× guesses, 50× prolongations, 49× pace

- **BOA1001** · unit `611` · `611-5` — pace: `Fast=0-10` -> `Fast=0-11` · WIP: [BOA1001.csv#L4407](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1001.csv#L4407) · TSV: [BOA1001.vert.tsv#L4407](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1001.vert.tsv#L4407)
- **BOA1002** · unit `160` · `160-1` — overlaps: `0-9(54)` -> `0-10(54)` · WIP: [BOA1002.csv#L1038](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1002.csv#L1038) · TSV: [BOA1002.vert.tsv#L1038](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1002.vert.tsv#L1038)
- **BOA1004** · unit `73` · `73-3` — overlaps: `8-9(24)` -> `_` · WIP: [BOA1004.csv#L446](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1004.csv#L446) · TSV: [BOA1004.vert.tsv#L446](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1004.vert.tsv#L446)
- **BOA1005** · unit `74` · `74-5` — pace: `Fast=0-11` -> `Fast=0-12` · WIP: [BOA1005.csv#L523](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1005.csv#L523) · TSV: [BOA1005.vert.tsv#L523](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1005.vert.tsv#L523)
- **BOA1006** · unit `15` · `15-0` — prolongations: `0x1` -> `1x1` · WIP: [BOA1006.csv#L73](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIP/BOA1006.csv#L73) · TSV: [BOA1006.vert.tsv#L73](file:///Users/ludovica/Documents/KIParla/moduli/KIP/tsv/BOA1006.vert.tsv#L73)
