# Patch Check Recap — KIPasti

**5** files · **5** changed · **1** needing review · **4** clean · **2** check items · **396** auto edits

**Clean (4):** `KPC001`, `KPC003`, `KPC008`, `KPN014`

## Summary — files needing review (1)

| File | Pos WARN | Deleted feat | Time conflict | Form != span | Errors | Auto-applied | Link |
|---|---:|---:|---:|---:|---:|---:|---|
| `KPC004` | 2 | 0 | 0 | 0 | 0 | 206 | [KPC004.vert.tsv](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC004.vert.tsv) |

## 1. Positional & Jefferson syntax warnings (2)

- [ ] **KPC004** · unit `68` [wip_csv] — unbalanced <>: pace not recomputed · edit WIP: [KPC004.csv#L406](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC004.csv#L406) · TSV: [KPC004.vert.tsv#L406](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC004.vert.tsv#L406)
  - before: `però<parlando lei>con dei suo(i) ami[ci]<,`
  - after: `però< parlando lei >con dei suo(i) ami[ci]<,`
- [ ] **KPC004** · unit `128` [wip_csv] — unbalanced <>: pace not recomputed · edit WIP: [KPC004.csv#L836](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC004.csv#L836) · TSV: [KPC004.vert.tsv#L836](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC004.vert.tsv#L836)
  - before: `però<con l' idea che lei>in qualche modo poi<torni e vivono>questa cosa insieme<`
  - after: `però< con l' idea che lei >in qualche modo poi< torni e vivono >questa cosa insieme<`

## Spot-check sample of auto-applied edits

Full auto-applied log: [applied-recap.md](file:///Users/ludovica/Documents/KIParla/lemmatization-project/patches/KIPasti/applied-recap.md)

### Added tokens (11)
Top patterns: 10× add (linguistic), 1× add (unknown)

- **KPC003** · unit `162` · `162-4` — add `a` (form `a`, `linguistic`) (Begin=511.883 ← `162-0`) · WIP: [KPC003.csv#L1035](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC003.csv#L1035) · TSV: [KPC003.vert.tsv#L1035](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC003.vert.tsv#L1035)
  - before: `parto anch' io eh`
  - after: `a parte anch' io eh`
- **KPC004** · unit `68` · `68-5` — add `però<` (form `però`, `linguistic`) (Begin=125.007 ← `68-0`) · WIP: [KPC004.csv#L406](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC004.csv#L406) · TSV: [KPC004.vert.tsv#L406](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC004.vert.tsv#L406)
  - before: `però<parlando lei>con dei suo(i) ami[ci]<,`
  - after: `però< parlando lei >con dei suo(i) ami[ci]<,`
- **KPC008** · unit `699` · `699-1` — add `]` (form `x`, `unknown`) (End=1725.43 ← `699-0`) · WIP: [KPC008.csv#L5168](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC008.csv#L5168) · TSV: [KPC008.vert.tsv#L5168](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC008.vert.tsv#L5168)
  - before: `[sì:]`
  - after: `[sì: ]`
- **KPN014** · unit `74` · `74-5` — add `vino,` (form `vino`, `linguistic`) (End=188.74 ← `74-4`) · WIP: [KPN014.csv#L370](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPN014.csv#L370) · TSV: [KPN014.vert.tsv#L370](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPN014.vert.tsv#L370)
  - before: `ci porteresti una bottiglia di:vino,`
  - after: `ci porteresti una bottiglia di: vino,`
- **KPC003** · unit `352` · `352-20` — add `(u)n` (form `un`, `linguistic`) · WIP: [KPC003.csv#L2343](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC003.csv#L2343) · TSV: [KPC003.vert.tsv#L2343](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC003.vert.tsv#L2343)
  - before: `mica per altro ma perché lo sai che (.) me fan freddo … (20 tok) … bagnata in spiaggia`
  - after: `mica per altro ma perché lo sai che (.) me fa (u)n … (21 tok) … bagnata in spiaggia`

### Deleted / merged tokens (5)
Top patterns: 5× merge/delete token

- **KPC003** · unit `99` · `99-4` — del `enne` (form `enne`) (End=319.33 → `99-3`) · WIP: [KPC003.csv#L616](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC003.csv#L616) · TSV: [KPC003.vert.tsv#L616](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC003.vert.tsv#L616)
  - before: `se sei un ottant' enne`
  - after: `se sei un ottantenne`
- **KPC003** · unit `219` · `219-1` — del `no` (form `no`) · WIP: [KPC003.csv#L1309](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC003.csv#L1309) · TSV: [KPC003.vert.tsv#L1309](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC003.vert.tsv#L1309)
  - before: `se no scusa eh`
  - after: `sennò scusa eh`
- **KPN014** · unit `212` · `212-5` — del `casa` (form `casa`) · WIP: [KPN014.csv#L1158](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPN014.csv#L1158) · TSV: [KPN014.vert.tsv#L1158](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPN014.vert.tsv#L1158)
  - before: `casa di: sua n~ ex casa di sua nonna`
  - after: `casa di: sua n~ excasa di sua nonna`
- **KPN014** · unit `270` · `270-6` — del `compagno` (form `compagno`) · WIP: [KPN014.csv#L1504](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPN014.csv#L1504) · TSV: [KPN014.vert.tsv#L1504](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPN014.vert.tsv#L1504)
  - before: `eh: ero con: un mio ex compagno di liceo`
  - after: `eh: ero con: un mio excompagno di liceo`
- **KPN014** · unit `355` · `355-8` — del `zag` (form `zag`) · WIP: [KPN014.csv#L2042](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPN014.csv#L2042) · TSV: [KPN014.vert.tsv#L2042](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPN014.vert.tsv#L2042)
  - before: `e i lati non erano tagliati a zig zag con la con … (20 tok) … ma eran dritti`
  - after: `e i lati non erano tagliati a zigzag con la con la … (19 tok) … ma eran dritti`

### Transcription span/form edits (116)
Top patterns: 9× form `xx` -> `x`, 3× `pappi` -> `puppy`, 3× `(.)` -> `(.)]`, 3× form `xxxx` -> `x`

- **KPC001** · unit `19` · `19-0` — span `# voi` -> `#voi` · WIP: [KPC001.csv#L53](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC001.csv#L53) · TSV: [KPC001.vert.tsv#L53](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC001.vert.tsv#L53)
  - before: `# voi co fate sabato`
  - after: `#voi co fate sabato`
- **KPC003** · unit `4` · `4-2` — span `pochini` -> `pochino` · form `pochini` -> `pochino` · WIP: [KPC003.csv#L21](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC003.csv#L21) · TSV: [KPC003.vert.tsv#L21](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC003.vert.tsv#L21)
  - before: `sì un pochini sì li ho fatti in xxx`
  - after: `sì un pochino sì li ho fatti in xxx`
- **KPC004** · unit `68` · `68-0` — span `però<parlando` -> `parlando` · form `peròparlando` -> `parlando` · align: `Begin=125.007` -> `_` · WIP: [KPC004.csv#L407](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC004.csv#L407) · TSV: [KPC004.vert.tsv#L407](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC004.vert.tsv#L407)
  - before: `però<parlando lei>con dei suo(i) ami[ci]<,`
  - after: `però< parlando lei >con dei suo(i) ami[ci]<,`
- **KPC008** · unit `20` · `20-20` — span `smarti` -> `smart` · form `smarti` -> `smart` · WIP: [KPC008.csv#L156](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC008.csv#L156) · TSV: [KPC008.vert.tsv#L156](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC008.vert.tsv#L156)
  - before: `e:hm: con la questione del covid quella che sta a washington ha … (22 tok) … fa] smarti working`
  - after: `e:hm: con la questione del covid quella che sta a washington ha … (22 tok) … fa] smart working`
- **KPN014** · unit `44` · `44-9` — span `abbaztanza` -> `abbastanza` · form `abbaztanza` -> `abbastanza` · WIP: [KPN014.csv#L206](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPN014.csv#L206) · TSV: [KPN014.vert.tsv#L206](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPN014.vert.tsv#L206)
  - before: `e ho dormito ancora perché non mi ero alzato abbaztanza tardi`
  - after: `e ho dormito ancora perché non mi ero alzato abbastanza tardi`

### Variation / NormForm / feature edits (235)
Top patterns: 189× code_variation: `_` -> `Language=eng`, 25× code_variation: `_` -> `Language=spa`, 7× code_variation: `_` -> `Language=fra`, 3× code_variation: `_` -> `Language=que`

- **KPC003** · unit `17` · `17-0` — `plea:se`: code_variation: `_` -> `Language=eng` · WIP: [KPC003.csv#L110](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC003.csv#L110) · TSV: [KPC003.vert.tsv#L110](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC003.vert.tsv#L110)
- **KPC004** · unit `24` · `24-2` — `la`: code_variation: `_` -> `Language=eng` · WIP: [KPC004.csv#L160](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC004.csv#L160) · TSV: [KPC004.vert.tsv#L160](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC004.vert.tsv#L160)
- **KPC008** · unit `114` · `114-16` — `sumak`: code_variation: `_` -> `Language=que` · WIP: [KPC008.csv#L848](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC008.csv#L848) · TSV: [KPC008.vert.tsv#L848](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC008.vert.tsv#L848)
- **KPC003** · unit `84` · `84-7` — `fo`: code_variation: `_` -> `Dialect=Yes|ItalianLemma=fare` · WIP: [KPC003.csv#L529](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC003.csv#L529) · TSV: [KPC003.vert.tsv#L529](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC003.vert.tsv#L529)
- **KPC004** · unit `24` · `24-3` — `la`: code_variation: `_` -> `Language=eng` · WIP: [KPC004.csv#L161](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC004.csv#L161) · TSV: [KPC004.vert.tsv#L161](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC004.vert.tsv#L161)

### Refreshed positional columns (29)
Top patterns: 19× overlaps, 4× guesses, 3× pace, 3× prolongations

- **KPC001** · unit `262` · `262-0` — overlaps: `0-5(73)` -> `0-6(73)` · WIP: [KPC001.csv#L1617](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC001.csv#L1617) · TSV: [KPC001.vert.tsv#L1617](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC001.vert.tsv#L1617)
- **KPC003** · unit `352` · `352-20` — guesses: `_` -> `0-1(0)` · WIP: [KPC003.csv#L2343](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC003.csv#L2343) · TSV: [KPC003.vert.tsv#L2343](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC003.vert.tsv#L2343)
- **KPC004** · unit `149` · `149-4` — overlaps: `_` -> `X(24)` · WIP: [KPC004.csv#L1030](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC004.csv#L1030) · TSV: [KPC004.vert.tsv#L1030](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC004.vert.tsv#L1030)
- **KPC008** · unit `43` · `43-10` — overlaps: `_` -> `X(17)` · WIP: [KPC008.csv#L331](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPC008.csv#L331) · TSV: [KPC008.vert.tsv#L331](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPC008.vert.tsv#L331)
- **KPN014** · unit `143` · `143-5` — overlaps: `_` -> `X(21)` · WIP: [KPN014.csv#L729](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/KIPasti/KPN014.csv#L729) · TSV: [KPN014.vert.tsv#L729](file:///Users/ludovica/Documents/KIParla/moduli/KIPasti/tsv/KPN014.vert.tsv#L729)
