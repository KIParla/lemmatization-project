# Patch Check Recap — KIPasti

**5** files · **5** changed · **1** needing review · **4** clean · **2** check items · **369** auto edits

**Clean (4):** [KPC001](KPC001.md), [KPC003](KPC003.md), [KPC008](KPC008.md), [KPN014](KPN014.md)

## Summary — files needing review (1)

| File | Pos WARN | Deleted feat | Time conflict | Form != span | Errors | Auto-applied | WIP CSV |
|---|---:|---:|---:|---:|---:|---:|---|
| [KPC004](KPC004.md) | 2 | 0 | 0 | 0 | 0 | 203 | [../../wip/KIPasti/KPC004.csv](../../wip/KIPasti/KPC004.csv) |

## 1. Positional & Jefferson syntax warnings (2)

- [ ] **KPC004** · unit `68` [wip_csv] — unbalanced <>: pace not recomputed · WIP: [../../wip/KIPasti/KPC004.csv#L406](../../wip/KIPasti/KPC004.csv#L406) · TSV: [KPC004.vert.tsv#L380](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC004.vert.tsv#L380)
  - before: `però<parlando lei>con dei suo(i) ami[ci]<,`
  - after: `però< parlando lei >con dei suo(i) ami[ci]<,`
- [ ] **KPC004** · unit `128` [wip_csv] — unbalanced <>: pace not recomputed · WIP: [../../wip/KIPasti/KPC004.csv#L836](../../wip/KIPasti/KPC004.csv#L836) · TSV: [KPC004.vert.tsv#L772](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC004.vert.tsv#L772)
  - before: `però<con l' idea che lei>in qualche modo poi<torni e vivono>questa cosa insieme<`
  - after: `però< con l' idea che lei >in qualche modo poi< torni e vivono >questa cosa insieme<`

## Spot-check sample of auto-applied edits

Full auto-applied log: [applied-recap.md](applied-recap.md)

### Added tokens (10)
Top patterns: 10× add (linguistic)

- **KPC003** · unit `162` · `162-4` — add `a` (form `a`, `linguistic`) (Begin=511.883 ← `162-0`) · WIP: [KPC003.csv#L1035](../../wip/KIPasti/KPC003.csv#L1035) · TSV: [KPC003.vert.tsv#L1007](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC003.vert.tsv#L1007)
  - before: `parto anch' io eh`
  - after: `a parte anch' io eh`
- **KPC004** · unit `68` · `68-5` — add `però<` (form `però`, `linguistic`) (Begin=125.007 ← `68-0`) · WIP: [KPC004.csv#L406](../../wip/KIPasti/KPC004.csv#L406) · TSV: [KPC004.vert.tsv#L380](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC004.vert.tsv#L380)
  - before: `però<parlando lei>con dei suo(i) ami[ci]<,`
  - after: `però< parlando lei >con dei suo(i) ami[ci]<,`
- **KPN014** · unit `74` · `74-5` — add `vino,` (form `vino`, `linguistic`) (End=188.74 ← `74-4`) · WIP: [KPN014.csv#L370](../../wip/KIPasti/KPN014.csv#L370) · TSV: [KPN014.vert.tsv#L331](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPN014.vert.tsv#L331)
  - before: `ci porteresti una bottiglia di:vino,`
  - after: `ci porteresti una bottiglia di: vino,`
- **KPC003** · unit `352` · `352-20` — add `(u)n` (form `un`, `linguistic`) · WIP: [KPC003.csv#L2343](../../wip/KIPasti/KPC003.csv#L2343) · TSV: [KPC003.vert.tsv#L2254](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC003.vert.tsv#L2254)
  - before: `mica per altro ma perché lo sai che (.) me fan freddo … (20 tok) … bagnata in spiaggia`
  - after: `mica per altro ma perché lo sai che (.) me fa (u)n … (21 tok) … bagnata in spiaggia`
- **KPC004** · unit `68` · `68-6` — add `lei` (form `lei`, `linguistic`) · WIP: [KPC004.csv#L408](../../wip/KIPasti/KPC004.csv#L408) · TSV: [KPC004.vert.tsv#L380](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC004.vert.tsv#L380)
  - before: `però<parlando lei>con dei suo(i) ami[ci]<,`
  - after: `però< parlando lei >con dei suo(i) ami[ci]<,`

### Deleted / merged tokens (5)
Top patterns: 5× merge/delete token

- **KPC003** · unit `99` · `99-4` — del `enne` (form `enne`) (End=319.33 → `99-3`) · WIP: [KPC003.csv#L616](../../wip/KIPasti/KPC003.csv#L616) · TSV: [KPC003.vert.tsv#L593](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC003.vert.tsv#L593)
  - before: `se sei un ottant' enne`
  - after: `se sei un ottantenne`
- **KPC003** · unit `219` · `219-1` — del `no` (form `no`) · WIP: [KPC003.csv#L1309](../../wip/KIPasti/KPC003.csv#L1309) · TSV: [KPC003.vert.tsv#L1268](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC003.vert.tsv#L1268)
  - before: `se no scusa eh`
  - after: `sennò scusa eh`
- **KPN014** · unit `212` · `212-5` — del `casa` (form `casa`) · WIP: [KPN014.csv#L1158](../../wip/KIPasti/KPN014.csv#L1158) · TSV: [KPN014.vert.tsv#L1068](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPN014.vert.tsv#L1068)
  - before: `casa di: sua n~ ex casa di sua nonna`
  - after: `casa di: sua n~ excasa di sua nonna`
- **KPN014** · unit `270` · `270-6` — del `compagno` (form `compagno`) · WIP: [KPN014.csv#L1504](../../wip/KIPasti/KPN014.csv#L1504) · TSV: [KPN014.vert.tsv#L1405](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPN014.vert.tsv#L1405)
  - before: `eh: ero con: un mio ex compagno di liceo`
  - after: `eh: ero con: un mio excompagno di liceo`
- **KPN014** · unit `355` · `355-8` — del `zag` (form `zag`) · WIP: [KPN014.csv#L2042](../../wip/KIPasti/KPN014.csv#L2042) · TSV: [KPN014.vert.tsv#L1912](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPN014.vert.tsv#L1912)
  - before: `e i lati non erano tagliati a zig zag con la con … (20 tok) … ma eran dritti`
  - after: `e i lati non erano tagliati a zigzag con la con la … (19 tok) … ma eran dritti`

### Transcription span/form edits (93)
Top patterns: 9× form `xx` -> `x`, 3× `pappi` -> `puppy`, 3× `(.)` -> `(.)]`, 3× form `xxxx` -> `x`

- **KPC001** · unit `57` · `57-4` — span `c~` -> `ci` · form `c~` -> `ci` · transcription_feats: `Interrupted=Yes` -> `_` · WIP: [KPC001.csv#L297](../../wip/KIPasti/KPC001.csv#L297) · TSV: [KPC001.vert.tsv#L283](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC001.vert.tsv#L283)
  - before: `eh ma là: (.) c~ vogli~ ci vuole più di mezz' ora di strada`
  - after: `eh ma là: (.) ci vogli~ ci vuole più di mezz' ora di strada`
- **KPC003** · unit `4` · `4-2` — span `pochini` -> `pochino` · form `pochini` -> `pochino` · WIP: [KPC003.csv#L21](../../wip/KIPasti/KPC003.csv#L21) · TSV: [KPC003.vert.tsv#L21](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC003.vert.tsv#L21)
  - before: `sì un pochini sì li ho fatti in xxx`
  - after: `sì un pochino sì li ho fatti in xxx`
- **KPC004** · unit `68` · `68-0` — span `però<parlando` -> `parlando` · form `peròparlando` -> `parlando` · align: `Begin=125.007` -> `_` · WIP: [KPC004.csv#L407](../../wip/KIPasti/KPC004.csv#L407) · TSV: [KPC004.vert.tsv#L380](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC004.vert.tsv#L380)
  - before: `però<parlando lei>con dei suo(i) ami[ci]<,`
  - after: `però< parlando lei >con dei suo(i) ami[ci]<,`
- **KPC008** · unit `20` · `20-20` — span `smarti` -> `smart` · form `smarti` -> `smart` · WIP: [KPC008.csv#L156](../../wip/KIPasti/KPC008.csv#L156) · TSV: [KPC008.vert.tsv#L146](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC008.vert.tsv#L146)
  - before: `e:hm: con la questione del covid quella che sta a washington ha … (22 tok) … fa] smarti working`
  - after: `e:hm: con la questione del covid quella che sta a washington ha … (22 tok) … fa] smart working`
- **KPN014** · unit `44` · `44-9` — span `abbaztanza` -> `abbastanza` · form `abbaztanza` -> `abbastanza` · WIP: [KPN014.csv#L206](../../wip/KIPasti/KPN014.csv#L206) · TSV: [KPN014.vert.tsv#L196](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPN014.vert.tsv#L196)
  - before: `e ho dormito ancora perché non mi ero alzato abbaztanza tardi`
  - after: `e ho dormito ancora perché non mi ero alzato abbastanza tardi`

### Variation / NormForm / feature edits (235)
Top patterns: 189× code_variation: `_` -> `Language=eng`, 25× code_variation: `_` -> `Language=spa`, 7× code_variation: `_` -> `Language=fra`, 3× code_variation: `_` -> `Language=que`

- **KPC003** · unit `17` · `17-0` — `plea:se`: code_variation: `_` -> `Language=eng` · WIP: [KPC003.csv#L110](../../wip/KIPasti/KPC003.csv#L110) · TSV: [KPC003.vert.tsv#L108](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC003.vert.tsv#L108)
- **KPC004** · unit `24` · `24-2` — `la`: code_variation: `_` -> `Language=eng` · WIP: [KPC004.csv#L160](../../wip/KIPasti/KPC004.csv#L160) · TSV: [KPC004.vert.tsv#L144](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC004.vert.tsv#L144)
- **KPC008** · unit `114` · `114-16` — `sumak`: code_variation: `_` -> `Language=que` · WIP: [KPC008.csv#L848](../../wip/KIPasti/KPC008.csv#L848) · TSV: [KPC008.vert.tsv#L802](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC008.vert.tsv#L802)
- **KPC003** · unit `84` · `84-7` — `fo`: code_variation: `_` -> `Dialect=Yes|ItalianLemma=fare` · WIP: [KPC003.csv#L529](../../wip/KIPasti/KPC003.csv#L529) · TSV: [KPC003.vert.tsv#L506](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC003.vert.tsv#L506)
- **KPC004** · unit `24` · `24-3` — `la`: code_variation: `_` -> `Language=eng` · WIP: [KPC004.csv#L161](../../wip/KIPasti/KPC004.csv#L161) · TSV: [KPC004.vert.tsv#L145](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC004.vert.tsv#L145)

### Refreshed positional columns (26)
Top patterns: 17× overlaps, 4× guesses, 3× pace, 2× prolongations

- **KPC001** · unit `262` · `262-0` — overlaps: `0-5(73)` -> `0-6(73)` · WIP: [KPC001.csv#L1617](../../wip/KIPasti/KPC001.csv#L1617) · TSV: [KPC001.vert.tsv#L1539](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC001.vert.tsv#L1539)
- **KPC003** · unit `352` · `352-20` — guesses: `_` -> `0-1(0)` · WIP: [KPC003.csv#L2343](../../wip/KIPasti/KPC003.csv#L2343) · TSV: [KPC003.vert.tsv#L2254](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC003.vert.tsv#L2254)
- **KPC004** · unit `149` · `149-4` — overlaps: `_` -> `X(24)` · WIP: [KPC004.csv#L1030](../../wip/KIPasti/KPC004.csv#L1030) · TSV: [KPC004.vert.tsv#L942](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC004.vert.tsv#L942)
- **KPC008** · unit `43` · `43-10` — overlaps: `_` -> `X(17)` · WIP: [KPC008.csv#L331](../../wip/KIPasti/KPC008.csv#L331) · TSV: [KPC008.vert.tsv#L315](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC008.vert.tsv#L315)
- **KPC001** · unit `376` · `376-1` — pace: `Fast=0-2` -> `Fast=0-6` · WIP: [KPC001.csv#L2314](../../wip/KIPasti/KPC001.csv#L2314) · TSV: [KPC001.vert.tsv#L2204](https://github.com/KIParla/KIPasti/blob/d2f68652abf0341aabeee46144447cb11573ffd0/tsv/KPC001.vert.tsv#L2204)
