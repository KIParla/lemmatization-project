# Da controllare

Stato dei dati in `wip/` al 2026-11-27. Sono segnalazioni e decisioni aperte, non tutte errori.

**Da guardare per primi:** i [probabili errori](PROBABILI-ERRORI.md) trovati con il controllo generale.

## Riepilogo

| # | Che cosa | Quantità | Dove |
|---|---|---|---|
| 1 | Coppie forma+UPOS con lemmi diversi | 69 | [report.md](report-incoerenze/report.md), gruppo C |
| 2 | Righe `X` da decidere | 113 | [x-da-decidere.md](report-incoerenze/x-da-decidere.md) |
| 3 | Lemmi maiuscoli non `PROPN` | 164 righe, 71 coppie lemma+UPOS | qui sotto |
| 4 | Segnaposto da uniformare | 19 righe | qui sotto |
| 5 | `PROPN` con lemma minuscolo | 5 righe | qui sotto |
| 6 | Righe `a`/`b` senza riga principale (BOD1011, BOD2007) | 18 | confermare che sono token da tenere |

Compila «Correzione» (`lemma / UPOS` se cambiano entrambi, `OK` per lasciare invariato). Il report del punto 1 viene riscritto quando si rigenera; questo file non è generato automaticamente da uno script del progetto.

## 3. Lemmi maiuscoli non PROPN

La correzione vale per tutte le righe con quel lemma e UPOS.

| Lemma | UPOS | Righe | Conversazioni | Correzione |
|---|---|---|---|---|
| `L2` | NOUN | 19 | BOA1001, BOA1002, BOA1003, BOA1004, BOA1005, BOA1007, BOA1009, BOA1012 | |
| `L2` | ADJ | 17 | BOA1001 | |
| `Dark` | ADJ | 10 | BOA3010 | |
| `Fragmenta` | NOUN | 9 | TOD1008 | |
| `Canzoniere` | NOUN | 8 | TOD1008 | |
| `PDF` | NOUN | 7 | BOA3004, BOD1001 | |
| `LS` | NOUN | 6 | BOA1001 | |
| `TDP` | NOUN | 5 | BOD1004 | |
| `Commedia` | NOUN | 4 | TOD1002, TOD1008 | |
| `DVD` | NOUN | 4 | BOD1001 | |
| `MGF` | NOUN | 4 | BOD1011 | |
| `English` | NOUN | 3 | BOA1010 | |
| `Africa` | NOUN | 2 | TOD1005 | |
| `CFU` | NOUN | 2 | BOD1004, BOD1011 | |
| `Dante` | NOUN | 2 | TOD1008 | |
| `LOL` | INTJ | 2 | BOA3010, BOD2009 | |
| `ONG` | NOUN | 2 | BOD1011 | |
| `Petrarca` | ADV | 2 | TOD1008 | |
| `ROS` | NOUN | 2 | BOD1004 | |
| `RSA` | NOUN | 2 | PBB004 | |
| `USB` | NOUN | 2 | BOD1001 | |
| `A1` | NOUN | 1 | BOA1005 | |
| `AMS` | NOUN | 1 | BOD1001 | |
| `Ale` | VERB | 1 | BOA3016 | |
| `America` | NOUN | 1 | BOA3021 | |
| `B1` | NOUN | 1 | BOA1005 | |
| `B2` | NOUN | 1 | BOA1005 | |
| `Ballarò` | VERB | 1 | BOD2005 | |
| `Beatrice` | VERB | 1 | TOD1008 | |
| `C1` | NOUN | 1 | BOA1005 | |
| `CNR` | NOUN | 1 | BOA1009 | |
| `Copenaghen` | NOUN | 1 | BOA1010 | |
| `DNA` | NOUN | 1 | BOD1004 | |
| `Daniel` | NOUN | 1 | BOD2009 | |
| `Dante` | ADP | 1 | TOD1008 | |
| `De` | ADP | 1 | TOD1008 | |
| `Divina` | PRON | 1 | BOA3021 | |
| `Egitto` | NOUN | 1 | TOD1005 | |
| `English` | ADJ | 1 | BOA1010 | |
| `Fragmenta` | VERB | 1 | TOD1008 | |
| `German` | ADJ | 1 | BOA1010 | |
| `Gesù` | PRON | 1 | BOD1001 | |
| `Gindibu` | X | 1 | TOD1005bis | |
| `Giovanna` | NOUN | 1 | BOD2005 | |
| `God` | NOUN | 1 | BOA3004 | |
| `Gorgerino` | NOUN | 1 | BOD1001 | |
| `IVA` | NOUN | 1 | BOA3004 | |
| `Italian` | ADJ | 1 | BOA1010 | |
| `Kurkh` | NOUN | 1 | TOD1005bis | |
| `LIM` | NOUN | 1 | BOD1011 | |
| `Leo` | NOUN | 1 | BOA3004 | |
| `Marietta` | NOUN | 1 | BOD1001 | |
| `Marocco` | NOUN | 1 | TOD1005 | |
| `Matteo` | NOUN | 1 | TOD1005bis | |
| `Monza` | NOUN | 1 | TOA3010 | |
| `Najd` | X | 1 | TOD1005bis | |
| `PC` | NOUN | 1 | BOA3021 | |
| `Palermo` | NOUN | 1 | BOD2005 | |
| `RNA` | NOUN | 1 | BOD1004 | |
| `Roma` | ADJ | 1 | TOA3006 | |
| `S.O.S.` | NOUN | 1 | BOA3017 | |
| `SD` | NOUN | 1 | BOA3013 | |
| `SMS` | NOUN | 1 | TOD1002 | |
| `SOS` | NOUN | 1 | BOA3021 | |
| `SVO` | NOUN | 1 | BOC1008 | |
| `Souls` | NOUN | 1 | BOA3010 | |
| `Spanish` | ADJ | 1 | BOA1010 | |
| `Stefania` | VERB | 1 | BOA3004 | |
| `Sībawayh` | PRON | 1 | TOD1005bis | |
| `TDP` | PRON | 1 | BOD1004 | |
| `Thibaut` | NOUN | 1 | TOC1006 | |

## 4. Segnaposto

Nelle coppie `PROPN` già corrette i lemmi sono `PLACE_NAME` (luoghi) e `TOWN_NAME` (paesi).

| Conversazione | token_id | Forma | Lemma | UPOS | Contesto | Correzione |
|---|---|---|---|---|---|---|
| BOA3001 | 907-4 | `@nomepaese` | `@nomepaese` | ADJ | abbiamo infamato (.) mezza [[@nomepaese]] e mezza bologna ((ride)) | |
| BOA3004 | 1188-0 | `@nome_luogo` | `[PLACENAME]` | X | [[@nome_luogo]] | |
| BOA3015 | 176-4 | `@nomepaese` | `@nomepaese` | NOUN | nel senso (.) a [[@nomepaese]] o in ticino perché (.) non mi | |
| BOD2007 | 11-6 | `@nomepaese,` | `x` | X | okay (.) allora (.) abito a [[@nomepaese,]] | |
| BOD2007 | 138-3 | `@nomepaese` | `x` | X | ehm diciamo che [[@nomepaese]] è una città (.) eh insomma (.) | |
| BOD2007 | 142-6 | `@nomepaese?` | `x` | X | e tu come come ti muovi per [[@nomepaese?]] | |
| BOD2007 | 155-18 | `@nomeluogo` | `x` | X | essendo dall' altra parte della città perché [[@nomeluogo]] è dalla parte opposta | |
| BOD2007 | 237-18 | `@nomepaese` | `x` | X | è tutta un' altra cosa rispetto a [[@nomepaese]] che è che è in provincia | |
| BOD2007 | 274-16 | `@nomepaese,` | `x` | X | andare a abitare cioè sempre qui a [[@nomepaese,]] (.) x però in casa in casa | |
| BOD2007 | 327-5 | `@nomepaese` | `x` | X | però ti piacerebbe rimanere a [[@nomepaese]] nonostante sia una piccola città | |
| BOD2007 | 328-3 | `@nomepaese` | `x` | X | ma sì (.) [[@nomepaese]] si vive bene alla fine | |
| BOD2007 | 349-2 | `@nomeluogo` | `x` | X | però cioè [[@nomeluogo]] alla fine t' ho detto è un | |
| BOD2007 | 380-12 | `@nomepaese?,` | `NOME_PAESE` | PROPN | trovare ogni tanto sono anche loro a [[@nomepaese?,]] | |
| BOD2007 | 381-7 | `@nomepaese,` | `NOME_PAESE` | PROPN | sì si no sono anche loro a [[@nomepaese,]] | |
| BOD2007 | 385-2 | `@nomeluogo` | `x` | X | tutti a [[@nomeluogo]] | |
| BOD2009 | 58-2 | `@nomeluogo` | `@nomeluogo` | NOUN | sono di [[@nomeluogo]] come tutta la mia famiglia | |
| TOA3010 | 369-0 | `@nomeluogo` | `@nomeluogo` | X | [[@nomeluogo]] | |
| TOA3010 | 370-0 | `@nomeluogo` | `@nomeluogo` | X | [[@nomeluogo]] | |
| TOA3010 | 372-0 | `@nomeluogo` | `@nomeluogo` | X | [[@nomeluogo]] è prima di dante | |

## 5. PROPN con lemma minuscolo

| Conversazione | token_id | Forma | Lemma | UPOS | Contesto | Correzione |
|---|---|---|---|---|---|---|
| BOA1017 | 149-3 | `de` | `de` | PROPN | classici cuore di [[de]] amicis eccetera | |
| BOD1011 | 1574-3 | `the` | `the` | PROPN | c' era save [[the]] children | |
| TOD1005bis | 451-6 | `al-kitāb` | `al-Kitāb` | PROPN | quello che si chiama solo [[al-kitāb]] | |
| KPC008 | 674-1 | `de` | `de` | PROPN | giuseppe [[de]] marzo e chi è cosa ha fatto | |
| KPC008 | 677-2 | `de` | `de` | PROPN | oppure sempre [[de]] marzo ma è un altro libero un | |

## Decisioni aperte

- [ ] **Code variation:** escludere dall'addestramento tutte le unità con `code_variation`, o solo quelle con dialetto? Ora che le parole straniere hanno `Language=`, la scelta riguarda più unità.
- [ ] **Titoli** (*Sister Act*, *Grey's Anatomy*): restano `X`, oppure ogni parola riceve il suo UPOS?
- [ ] **File gold:** confermare che i 59 file lo sono.
- [ ] **Split** (S-A–S-E nel piano), macchina remota e trasferimento dei dati, chi lancia gli esperimenti e chi controlla gli errori.

## Per ora non serve controllare

- 1488 righe con lemma o UPOS vuoto: sono tutte in unità con `code_variation`.
- 20 forme con sottorighe diverse dalla riga principale, in BOD1001 e BOA3004.

Vanno riprese se le unità con dialetto entrano nell'addestramento.

## Fuori da `wip/` (moduli)

- [ ] TSV di KIP da correggere per BOA3018, BOA3021, TOA1006 e TOC1006: rigenerare le patch dai CSV attuali; non fare push di `dev` prima.
- [ ] TSV di BOC1001 (`55-9`) e TOA3008 (`936-15`): due speaker nella stessa unità.
- [ ] Le correzioni di trascrizione fatte dopo le patch (per esempio `booleani` in BOD1005) vanno riportate nel modulo.
