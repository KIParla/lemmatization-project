# Patch Check Recap — ParlaTO

**2** files · **2** changed · **0** needing review · **2** clean · **0** check items · **16** auto edits

**Clean (2):** [PTA002](PTA002.md), [PTB005](PTB005.md)

No manual checks needed.

## Spot-check sample of auto-applied edits

Full auto-applied log: [applied-recap.md](applied-recap.md)

### Transcription span/form edits (5)
Top patterns: 1× `prudono` -> `producono`, 1× `(.)` -> `[(.)`, 1× `[noi]` -> `noi]`, 1× `[O]` -> `[O`

- **PTA002** · unit `81` · `81-11` — span `prudono` -> `producono` · form `prudono` -> `producono` · WIP: [PTA002.csv#L306](../../wip/ParlaTO/PTA002.csv#L306) · TSV: [PTA002.vert.tsv#L298](https://github.com/KIParla/ParlaTO/blob/bd67a5cdbc140996bddc7148eb34700b36f55d49/tsv/PTA002.vert.tsv#L298)
  - before: `praticamente (.) ci sono (.) eh ditte come noi (.) che prudono … (18 tok) … e viteria <normale>`
  - after: `praticamente (.) ci sono (.) eh ditte come noi (.) che producono … (18 tok) … e viteria <normale>`
- **PTA002** · unit `106` · `106-7` — span `(.)` -> `[(.)` · WIP: [PTA002.csv#L435](../../wip/ParlaTO/PTA002.csv#L435) · TSV: [PTA002.vert.tsv#L417](https://github.com/KIParla/ParlaTO/blob/bd67a5cdbc140996bddc7148eb34700b36f55d49/tsv/PTA002.vert.tsv#L417)
  - before: `no io gestisco cantieri sto sui cantieri (.) [noi] siamo: un' azienda familiare`
  - after: `no io gestisco cantieri sto sui cantieri [(.) noi] siamo: un' azienda familiare`
- **PTA002** · unit `106` · `106-8` — span `[noi]` -> `noi]` · WIP: [PTA002.csv#L436](../../wip/ParlaTO/PTA002.csv#L436) · TSV: [PTA002.vert.tsv#L418](https://github.com/KIParla/ParlaTO/blob/bd67a5cdbc140996bddc7148eb34700b36f55d49/tsv/PTA002.vert.tsv#L418)
  - before: `no io gestisco cantieri sto sui cantieri (.) [noi] siamo: un' azienda familiare`
  - after: `no io gestisco cantieri sto sui cantieri [(.) noi] siamo: un' azienda familiare`
- **PTA002** · unit `143` · `143-6` — span `[O]` -> `[O` · WIP: [PTA002.csv#L652](../../wip/ParlaTO/PTA002.csv#L652) · TSV: [PTA002.vert.tsv#L620](https://github.com/KIParla/ParlaTO/blob/bd67a5cdbc140996bddc7148eb34700b36f55d49/tsv/PTA002.vert.tsv#L620)
  - before: `e dare la delibera all' autocircolazione [O] (.) bocciarla`
  - after: `e dare la delibera all' autocircolazione [O (.)] bocciarla`
- **PTA002** · unit `143` · `143-7` — span `(.)` -> `(.)]` · WIP: [PTA002.csv#L653](../../wip/ParlaTO/PTA002.csv#L653) · TSV: [PTA002.vert.tsv#L621](https://github.com/KIParla/ParlaTO/blob/bd67a5cdbc140996bddc7148eb34700b36f55d49/tsv/PTA002.vert.tsv#L621)
  - before: `e dare la delibera all' autocircolazione [O] (.) bocciarla`
  - after: `e dare la delibera all' autocircolazione [O (.)] bocciarla`

### Variation / NormForm / feature edits (9)
Top patterns: 3× code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=incaricare`, 1× code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=essere`, 1× code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=arrivare`, 1× code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=salire`

- **PTB005** · unit `20` · `20-9` — `ncarcà`: code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=incaricare` · WIP: [PTB005.csv#L102](../../wip/ParlaTO/PTB005.csv#L102) · TSV: [PTB005.vert.tsv#L100](https://github.com/KIParla/ParlaTO/blob/bd67a5cdbc140996bddc7148eb34700b36f55d49/tsv/PTB005.vert.tsv#L100)
- **PTB005** · unit `21` · `21-4` — `ncarcà`: code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=incaricare` · WIP: [PTB005.csv#L107](../../wip/ParlaTO/PTB005.csv#L107) · TSV: [PTB005.vert.tsv#L105](https://github.com/KIParla/ParlaTO/blob/bd67a5cdbc140996bddc7148eb34700b36f55d49/tsv/PTB005.vert.tsv#L105)
- **PTB005** · unit `24` · `24-6` — `seme`: code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=essere` · WIP: [PTB005.csv#L125](../../wip/ParlaTO/PTB005.csv#L125) · TSV: [PTB005.vert.tsv#L123](https://github.com/KIParla/ParlaTO/blob/bd67a5cdbc140996bddc7148eb34700b36f55d49/tsv/PTB005.vert.tsv#L123)
- **PTB005** · unit `24` · `24-8` — `arruate`: code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=arrivare` · WIP: [PTB005.csv#L127](../../wip/ParlaTO/PTB005.csv#L127) · TSV: [PTB005.vert.tsv#L125](https://github.com/KIParla/ParlaTO/blob/bd67a5cdbc140996bddc7148eb34700b36f55d49/tsv/PTB005.vert.tsv#L125)
- **PTB005** · unit `25` · `25-7` — `ncarcà`: code_variation: `ContainsVariation=Yes|Code=Underspecified` -> `ContainsVariation=Yes|Code=Underspecified|Dialect=Yes|ItalianLemma=incaricare` · WIP: [PTB005.csv#L137](../../wip/ParlaTO/PTB005.csv#L137) · TSV: [PTB005.vert.tsv#L135](https://github.com/KIParla/ParlaTO/blob/bd67a5cdbc140996bddc7148eb34700b36f55d49/tsv/PTB005.vert.tsv#L135)

### Refreshed positional columns (2)
Top patterns: 2× overlaps

- **PTA002** · unit `106` · `106-7` — overlaps: `_` -> `X(18)` · WIP: [PTA002.csv#L435](../../wip/ParlaTO/PTA002.csv#L435) · TSV: [PTA002.vert.tsv#L417](https://github.com/KIParla/ParlaTO/blob/bd67a5cdbc140996bddc7148eb34700b36f55d49/tsv/PTA002.vert.tsv#L417)
- **PTA002** · unit `143` · `143-7` — overlaps: `_` -> `X(29)` · WIP: [PTA002.csv#L653](../../wip/ParlaTO/PTA002.csv#L653) · TSV: [PTA002.vert.tsv#L621](https://github.com/KIParla/ParlaTO/blob/bd67a5cdbc140996bddc7148eb34700b36f55d49/tsv/PTA002.vert.tsv#L621)
