# Patch Check Recap — ParlaTO

**2** files · **2** changed · **0** needing review · **2** clean · **0** check items · **24** auto edits

**Clean (2):** `PTA002`, `PTB005`

No manual checks needed.

## Spot-check sample of auto-applied edits

Full auto-applied log: [applied-recap.md](file:///Users/ludovica/Documents/KIParla/lemmatization-project/patches/ParlaTO/applied-recap.md)

### Transcription span/form edits (13)
Top patterns: 2× `# ma` -> `ma`, 1× `prudono` -> `producono`, 1× `(.)` -> `[(.)`, 1× `[noi]` -> `noi]`

- **PTA002** · unit `81` · `81-11` — span `prudono` -> `producono` · form `prudono` -> `producono` · WIP: [PTA002.csv#L306](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/ParlaTO/PTA002.csv#L306) · TSV: [PTA002.vert.tsv#L306](file:///Users/ludovica/Documents/KIParla/moduli/ParlaTO/tsv/PTA002.vert.tsv#L306)
  - before: `praticamente (.) ci sono (.) eh ditte come noi (.) che prudono … (18 tok) … e viteria <normale>`
  - after: `praticamente (.) ci sono (.) eh ditte come noi (.) che producono … (18 tok) … e viteria <normale>`
- **PTB005** · unit `20` · `20-0` — span `# e` -> `e` · WIP: [PTB005.csv#L93](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/ParlaTO/PTB005.csv#L93) · TSV: [PTB005.vert.tsv#L93](file:///Users/ludovica/Documents/KIParla/moduli/ParlaTO/tsv/PTB005.vert.tsv#L93)
  - before: `# e lui ma no zia pia non te ne ncarcà`
  - after: `e lui ma no zia pia non te ne ncarcà`
- **PTA002** · unit `106` · `106-7` — span `(.)` -> `[(.)` · transcription_feats: `_` -> `Intonation=Falling` · WIP: [PTA002.csv#L435](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/ParlaTO/PTA002.csv#L435) · TSV: [PTA002.vert.tsv#L435](file:///Users/ludovica/Documents/KIParla/moduli/ParlaTO/tsv/PTA002.vert.tsv#L435)
  - before: `no io gestisco cantieri sto sui cantieri (.) [noi] siamo: un' azienda familiare`
  - after: `no io gestisco cantieri sto sui cantieri [(.) noi] siamo: un' azienda familiare`
- **PTB005** · unit `21` · `21-0` — span `# tu` -> `tu` · WIP: [PTB005.csv#L103](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/ParlaTO/PTB005.csv#L103) · TSV: [PTB005.vert.tsv#L103](file:///Users/ludovica/Documents/KIParla/moduli/ParlaTO/tsv/PTB005.vert.tsv#L103)
  - before: `# tu non te ne ncarcà e allora ((ride))`
  - after: `tu non te ne ncarcà e allora ((ride))`
- **PTA002** · unit `106` · `106-8` — span `[noi]` -> `noi]` · WIP: [PTA002.csv#L436](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/ParlaTO/PTA002.csv#L436) · TSV: [PTA002.vert.tsv#L436](file:///Users/ludovica/Documents/KIParla/moduli/ParlaTO/tsv/PTA002.vert.tsv#L436)
  - before: `no io gestisco cantieri sto sui cantieri (.) [noi] siamo: un' azienda familiare`
  - after: `no io gestisco cantieri sto sui cantieri [(.) noi] siamo: un' azienda familiare`

### Variation / NormForm / feature edits (9)
Top patterns: 3× code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=incaricare`, 1× code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=essere`, 1× code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=arrivare`, 1× code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=salire`

- **PTB005** · unit `20` · `20-9` — `ncarcà`: code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=incaricare` · WIP: [PTB005.csv#L102](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/ParlaTO/PTB005.csv#L102) · TSV: [PTB005.vert.tsv#L102](file:///Users/ludovica/Documents/KIParla/moduli/ParlaTO/tsv/PTB005.vert.tsv#L102)
- **PTB005** · unit `21` · `21-4` — `ncarcà`: code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=incaricare` · WIP: [PTB005.csv#L107](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/ParlaTO/PTB005.csv#L107) · TSV: [PTB005.vert.tsv#L107](file:///Users/ludovica/Documents/KIParla/moduli/ParlaTO/tsv/PTB005.vert.tsv#L107)
- **PTB005** · unit `24` · `24-6` — `seme`: code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=essere` · WIP: [PTB005.csv#L125](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/ParlaTO/PTB005.csv#L125) · TSV: [PTB005.vert.tsv#L125](file:///Users/ludovica/Documents/KIParla/moduli/ParlaTO/tsv/PTB005.vert.tsv#L125)
- **PTB005** · unit `24` · `24-8` — `arruate`: code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=arrivare` · WIP: [PTB005.csv#L127](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/ParlaTO/PTB005.csv#L127) · TSV: [PTB005.vert.tsv#L127](file:///Users/ludovica/Documents/KIParla/moduli/ParlaTO/tsv/PTB005.vert.tsv#L127)
- **PTB005** · unit `25` · `25-7` — `ncarcà`: code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=incaricare` · WIP: [PTB005.csv#L137](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/ParlaTO/PTB005.csv#L137) · TSV: [PTB005.vert.tsv#L137](file:///Users/ludovica/Documents/KIParla/moduli/ParlaTO/tsv/PTB005.vert.tsv#L137)

### Refreshed positional columns (2)
Top patterns: 2× overlaps

- **PTA002** · unit `106` · `106-7` — overlaps: `_` -> `X(18)` · WIP: [PTA002.csv#L435](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/ParlaTO/PTA002.csv#L435) · TSV: [PTA002.vert.tsv#L435](file:///Users/ludovica/Documents/KIParla/moduli/ParlaTO/tsv/PTA002.vert.tsv#L435)
- **PTA002** · unit `143` · `143-7` — overlaps: `_` -> `X(29)` · WIP: [PTA002.csv#L653](file:///Users/ludovica/Documents/KIParla/lemmatization-project/wip/ParlaTO/PTA002.csv#L653) · TSV: [PTA002.vert.tsv#L653](file:///Users/ludovica/Documents/KIParla/moduli/ParlaTO/tsv/PTA002.vert.tsv#L653)
