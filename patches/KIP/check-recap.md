# Patch Check Recap — KIP

**50** files · **50** changed · **3** needing review · **47** clean · **3** check items · **4190** auto edits · **26** `@nome -> [...]` anonymizations ignored

**Clean (47):** [BOA1001](BOA1001.md), [BOA1002](BOA1002.md), [BOA1003](BOA1003.md), [BOA1004](BOA1004.md), [BOA1005](BOA1005.md), [BOA1006](BOA1006.md), [BOA1007](BOA1007.md), [BOA1008](BOA1008.md), [BOA1009](BOA1009.md), [BOA1010](BOA1010.md), [BOA1011](BOA1011.md), [BOA1012](BOA1012.md), [BOA1014](BOA1014.md), [BOA1015](BOA1015.md), [BOA1017](BOA1017.md), [BOA1025](BOA1025.md), [BOA3004](BOA3004.md), [BOA3010](BOA3010.md), [BOA3011](BOA3011.md), [BOA3012](BOA3012.md), [BOA3013](BOA3013.md), [BOA3015](BOA3015.md), [BOA3016](BOA3016.md), [BOA3018](BOA3018.md), [BOA3021](BOA3021.md), [BOC1001](BOC1001.md), [BOC1008](BOC1008.md), [BOC1009](BOC1009.md), [BOD1001](BOD1001.md), [BOD1003](BOD1003.md), [BOD1004](BOD1004.md), [BOD1005](BOD1005.md), [BOD1011](BOD1011.md), [BOD2005](BOD2005.md), [BOD2007](BOD2007.md), [BOD2009](BOD2009.md), [BOD2018](BOD2018.md), [TOA1006](TOA1006.md), [TOA3006](TOA3006.md), [TOA3008](TOA3008.md), [TOA3010](TOA3010.md), [TOC1006](TOC1006.md), [TOD1002](TOD1002.md), [TOD1005](TOD1005.md), [TOD1005bis](TOD1005bis.md), [TOD1008](TOD1008.md), [TOD1016](TOD1016.md)

## Summary — files needing review (3)

| File | Pos WARN | Deleted feat | Time conflict | Form != span | Errors | Auto-applied | WIP CSV |
|---|---:|---:|---:|---:|---:|---:|---|
| [BOA3001](BOA3001.md) | 1 | 0 | 0 | 0 | 0 | 73 | [../../wip/KIP/BOA3001.csv](../../wip/KIP/BOA3001.csv) |
| [BOA3017](BOA3017.md) | 1 | 0 | 0 | 0 | 0 | 201 | [../../wip/KIP/BOA3017.csv](../../wip/KIP/BOA3017.csv) |
| [BOC1005](BOC1005.md) | 1 | 0 | 0 | 0 | 0 | 99 | [../../wip/KIP/BOC1005.csv](../../wip/KIP/BOC1005.csv) |

## 1. Positional & Jefferson syntax warnings (3)

- [ ] **BOA3001** · unit `327` [wip_csv / tsv_after_apply] — 1 overlap bracket(s), 0 overlap number(s) in the reference · WIP: [../../wip/KIP/BOA3001.csv#L1739](../../wip/KIP/BOA3001.csv#L1739) · TSV: [BOA3001.vert.tsv#L1688](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA3001.vert.tsv#L1688)
  - before: `oggi c' era.`
  - after: `oggi c' [era].`
- [ ] **BOA3017** · unit `623` [wip_csv / tsv_after_apply] — 2 overlap bracket(s), 0 overlap number(s) in the reference · WIP: [../../wip/KIP/BOA3017.csv#L2660](../../wip/KIP/BOA3017.csv#L2660) · TSV: [BOA3017.vert.tsv#L2539](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA3017.vert.tsv#L2539)
  - before: `[s~ sai che se l' è (mangiat]o)] intero quello grosso gliel' ho … (20 tok) … n' ha lasciato]`
  - after: `[s~ sai che se l' è (mangiat]o) intero quello grosso gliel' ho … (20 tok) … n' ha lasciato]`
- [ ] **BOC1005** · unit `389` [wip_csv / tsv_after_apply] — 4 overlap bracket(s), 1 overlap number(s) in the reference · WIP: [../../wip/KIP/BOC1005.csv#L3523](../../wip/KIP/BOC1005.csv#L3523) · TSV: [BOC1005.vert.tsv#L3202](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOC1005.vert.tsv#L3202)
  - before: `[avvi]ene poi anche oggi [eh, nel senso che] i laboratori lin[guistici sono] … (40 tok) … lavoro più individuale,`
  - after: `[avvi]ene poi anche oggi [eh, nel senso che] i laboratori lin[guistici sono] … (39 tok) … lavoro più individuale,`

## Spot-check sample of auto-applied edits

Full auto-applied log: [applied-recap.md](applied-recap.md)

### Added tokens (182)
Top patterns: 171× add (linguistic), 9× add (shortpause), 1× add (unknown), 1× add (nonverbalbehavior)

- **BOA1003** · unit `37` · `37-7` — add `uno` (form `uno`, `linguistic`) · WIP: [BOA1003.csv#L274](../../wip/KIP/BOA1003.csv#L274) · TSV: [BOA1003.vert.tsv#L255](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1003.vert.tsv#L255)
  - before: `[ne scelgo]uno di questi e lo sosti[tuisco],`
  - after: `[ne scelgo] uno di questi e lo sosti[tuisco],`
- **BOA1004** · unit `73` · `73-6` — add `[a]` (form `a`, `linguistic`) · WIP: [BOA1004.csv#L447](../../wip/KIP/BOA1004.csv#L447) · TSV: [BOA1004.vert.tsv#L415](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1004.vert.tsv#L415)
  - before: `sarà comunque ridotta rispetto[a]quel quel programma.`
  - after: `sarà comunque ridotta rispetto [a] quel quel programma.`
- **BOA1005** · unit `84` · `84-1` — add `hyland` (form `hyland`, `linguistic`) (End=229.591 ← `84-0`) · WIP: [BOA1005.csv#L593](../../wip/KIP/BOA1005.csv#L593) · TSV: [BOA1005.vert.tsv#L542](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1005.vert.tsv#L542)
  - before: `[okay].`
  - after: `[okay]. hyland`
- **BOA1009** · unit `126` · `126-6` — add `i` (form `i`, `linguistic`) · WIP: [BOA1009.csv#L1064](../../wip/KIP/BOA1009.csv#L1064) · TSV: [BOA1009.vert.tsv#L941](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1009.vert.tsv#L941)
  - before: `gialli gi a elle elle i`
  - after: `gialli gi i a elle elle i`
- **BOA1010** · unit `248` · `248-21` — add `gli` (form `gli`, `linguistic`) · WIP: [BOA1010.csv#L1791](../../wip/KIP/BOA1010.csv#L1791) · TSV: [BOA1010.vert.tsv#L1676](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1010.vert.tsv#L1676)
  - before: `[non è non è] lo [stes]so [dipa]ritmento cioè eh m:h <è tra … (21 tok) … per gli erasmus.`
  - after: `[non è non è] lo [stes]so [dipa]rtimento cioè eh m:h <è tra … (22 tok) … per gli erasmus.`

### Deleted / merged tokens (222)
Top patterns: 222× merge/delete token

- **BOA1002** · unit `8` · `8-5` — del `due.` (form `due`) (End=49.308 → `8-4`) · WIP: [BOA1002.csv#L46](../../wip/KIP/BOA1002.csv#L46) · TSV: [BOA1002.vert.tsv#L40](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1002.vert.tsv#L40)
  - before: `[eh] sì. italiano come elle due.`
  - after: `[eh] sì. italiano come elledue.`
- **BOA1003** · unit `38` · `38-8` — del `due` (form `due`) · WIP: [BOA1003.csv#L287](../../wip/KIP/BOA1003.csv#L287) · TSV: [BOA1003.vert.tsv#L269](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1003.vert.tsv#L269)
  - before: `[entram]bi riguardano l' italiano per lo studio elle due per lo studio delle [(discipli]ne).`
  - after: `[entram]bi riguardano l' italiano per lo studio elledue per lo studio delle [(discipli]ne).`
- **BOA1004** · unit `12` · `12-7` — del `due]` (form `due`) (overlaps=`0-3(2)` → `12-6` (shifted +4)) · WIP: [BOA1004.csv#L57](../../wip/KIP/BOA1004.csv#L57) · TSV: [BOA1004.vert.tsv#L53](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1004.vert.tsv#L53)
  - before: `[ho da]to [l' esame di: didattica elle due] in triennale,`
  - after: `[ho da]to [l' esame di: didattica elledue] in triennale,`
- **BOA1005** · unit `48` · `48-7` — del `due.` (form `due`) (End=121.933 → `48-6`) · WIP: [BOA1005.csv#L342](../../wip/KIP/BOA1005.csv#L342) · TSV: [BOA1005.vert.tsv#L310](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1005.vert.tsv#L310)
  - before: `dall' ita~ dall' inglese all' italiano: elle due.`
  - after: `dall' ita~ dall' inglese all' italiano: elledue.`
- **BOA1007** · unit `4` · `4-11` — del `due.` (form `due`) (End=15.118 → `4-10`) · WIP: [BOA1007.csv#L22](../../wip/KIP/BOA1007.csv#L22) · TSV: [BOA1007.vert.tsv#L20](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1007.vert.tsv#L20)
  - before: `per i~ per l' esame di didattica: delle lingue italiano elle due.`
  - after: `per i~ per l' esame di didattica: delle lingue italiano elledue.`

### Transcription span/form edits (1618)
Top patterns: 24× `(ha` -> `ha`, 24× `si` -> `sì`, 23× form `xxx` -> `x`, 22× form `@nomepaese` -> `[TOWN_NAME]`

- **BOA1001** · unit `200` · `200-5` — span `dell~` -> `del` · form `dell~` -> `del` · transcription_feats: `Interrupted=Yes|ProsodicLink=Yes` -> `ProsodicLink=Yes` · WIP: [BOA1001.csv#L1373](../../wip/KIP/BOA1001.csv#L1373) · TSV: [BOA1001.vert.tsv#L1251](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1001.vert.tsv#L1251)
  - before: `e::h il numero di ore:: dell~ m:h [cioè il il] mh lo … (21 tok) … programmazione nei programmi,`
  - after: `e::h il numero di ore:: del m:h [cioè il il] mh lo … (21 tok) … programmazione nei programmi,`
- **BOA1002** · unit `8` · `8-4` — span `elle` -> `elledue.` · form `elle` -> `elledue` · transcription_feats: `_` -> `Intonation=Falling|NormForm=L2`; align: `_` -> `End=49.308` · WIP: [BOA1002.csv#L46](../../wip/KIP/BOA1002.csv#L46) · TSV: [BOA1002.vert.tsv#L40](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1002.vert.tsv#L40)
  - before: `[eh] sì. italiano come elle due.`
  - after: `[eh] sì. italiano come elledue.`
- **BOA1003** · unit `19` · `19-15` — span `xxxx` -> `serragiotto` · form `xxxx` -> `serragiotto` · type: `unknown` -> `linguistic` · WIP: [BOA1003.csv#L122](../../wip/KIP/BOA1003.csv#L122) · TSV: [BOA1003.vert.tsv#L112](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1003.vert.tsv#L112)
  - before: `[e: alla] ca' foscari, c' era anche appunto (pao~) pallotti, ([va]goni), >e: infatti alcuni< e xxxx`
  - after: `[e: alla] ca' foscari, c' era anche appunto (pao~) pallotti, ([va]goni), >e: infatti alcuni< e serragiotto`
- **BOA1004** · unit `12` · `12-6` — span `elle` -> `elledue]` · form `elle` -> `elledue` · transcription_feats: `_` -> `NormForm=L2`; overlaps: `0-4(2)` -> `0-7(2)` · WIP: [BOA1004.csv#L57](../../wip/KIP/BOA1004.csv#L57) · TSV: [BOA1004.vert.tsv#L53](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1004.vert.tsv#L53)
  - before: `[ho da]to [l' esame di: didattica elle due] in triennale,`
  - after: `[ho da]to [l' esame di: didattica elledue] in triennale,`
- **BOA1005** · unit `48` · `48-6` — span `elle` -> `elledue.` · form `elle` -> `elledue` · transcription_feats: `_` -> `Intonation=Falling|NormForm=L2`; align: `_` -> `End=121.933` · WIP: [BOA1005.csv#L342](../../wip/KIP/BOA1005.csv#L342) · TSV: [BOA1005.vert.tsv#L310](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1005.vert.tsv#L310)
  - before: `dall' ita~ dall' inglese all' italiano: elle due.`
  - after: `dall' ita~ dall' inglese all' italiano: elledue.`

### Variation / NormForm / feature edits (1854)
Top patterns: 732× code_variation: `_` -> `Dialect=Yes`, 280× code_variation: `_` -> `Language=eng`, 100× code_variation: `_` -> `Language=lat`, 28× code_variation: `_` -> `Language=spa`

- **BOA1001** · unit `67` · `67-5` — `c'`: transcription_feats: `Truncated=Yes` -> `_` · space_after: `_` -> `SpaceAfter=No` · WIP: [BOA1001.csv#L450](../../wip/KIP/BOA1001.csv#L450) · TSV: [BOA1001.vert.tsv#L426](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1001.vert.tsv#L426)
- **BOA1005** · unit `83` · `83-8` — `second`: code_variation: `_` -> `Language=eng` · WIP: [BOA1005.csv#L583](../../wip/KIP/BOA1005.csv#L583) · TSV: [BOA1005.vert.tsv#L533](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1005.vert.tsv#L533)
- **BOA1006** · unit `83` · `83-12` — `benedict`: code_variation: `_` -> `Language=eng` · WIP: [BOA1006.csv#L672](../../wip/KIP/BOA1006.csv#L672) · TSV: [BOA1006.vert.tsv#L616](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1006.vert.tsv#L616)
- **BOA1009** · unit `4` · `4-3` — `child`: code_variation: `_` -> `Language=eng` · WIP: [BOA1009.csv#L43](../../wip/KIP/BOA1009.csv#L43) · TSV: [BOA1009.vert.tsv#L35](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1009.vert.tsv#L35)
- **BOA1010** · unit `217` · `217-10` — `of`: code_variation: `_` -> `Language=eng` · WIP: [BOA1010.csv#L1480](../../wip/KIP/BOA1010.csv#L1480) · TSV: [BOA1010.vert.tsv#L1404](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1010.vert.tsv#L1404)

### Refreshed positional columns (314)
Top patterns: 144× overlaps, 64× guesses, 55× pace, 51× prolongations

- **BOA1001** · unit `611` · `611-5` — pace: `Fast=0-10` -> `Fast=0-11` · WIP: [BOA1001.csv#L4407](../../wip/KIP/BOA1001.csv#L4407) · TSV: [BOA1001.vert.tsv#L3990](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1001.vert.tsv#L3990)
- **BOA1002** · unit `160` · `160-1` — overlaps: `0-9(54)` -> `0-10(54)` · WIP: [BOA1002.csv#L1038](../../wip/KIP/BOA1002.csv#L1038) · TSV: [BOA1002.vert.tsv#L967](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1002.vert.tsv#L967)
- **BOA1003** · unit `60` · `60-0` — pace: `_` -> `Fast=0-2` · WIP: [BOA1003.csv#L402](../../wip/KIP/BOA1003.csv#L402) · TSV: [BOA1003.vert.tsv#L373](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1003.vert.tsv#L373)
- **BOA1004** · unit `73` · `73-3` — overlaps: `8-9(24)` -> `_` · WIP: [BOA1004.csv#L446](../../wip/KIP/BOA1004.csv#L446) · TSV: [BOA1004.vert.tsv#L418](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1004.vert.tsv#L418)
- **BOA1005** · unit `74` · `74-5` — pace: `Fast=0-11` -> `Fast=0-12` · WIP: [BOA1005.csv#L523](../../wip/KIP/BOA1005.csv#L523) · TSV: [BOA1005.vert.tsv#L473](https://github.com/KIParla/KIP/blob/241ec7e4ae01ba38eef9eccb2736f347fcb75c7f/tsv/BOA1005.vert.tsv#L473)
