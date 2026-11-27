# Report delle incoerenze in `wip/`

Generato da `src/report_incoerenze.py`. Sono **segnalazioni**, non errori accertati.
File: 59. Righe: 301487. Occorrenze da controllare: [occorrenze.csv](occorrenze.csv).

## 1. Formato delle etichette

| Controllo                                | Righe | File | Valori più frequenti                                                                                                                                                                                                                                            |
| ---------------------------------------- | ----- | ---- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| lemma o UPOS vuoto                       | 1488  | 12   |                                                                                                                                                                                                                                                                 |
| X con lemma diverso da x                 | 211   | 29   | `beta` (9), `m` (7), `l` (7), `tau` (7)                                                                                                                                                                                                                         |
| lemma maiuscolo non PROPN                | 193   | 33   | `L2 / NOUN` (19), `L2 / ADJ` (17), `Italia / NOUN` (10), `Dark / ADJ` (10)                                                                                                                                                                                      |
| PROPN con lemma minuscolo                | 22    | 9    | `x` (12), `de` (3), `school` (1), `niente` (1)                                                                                                                                                                                                                  |
| sottorighe diverse dalla riga principale | 20    | 2    | `principale _ / VERB+PRON; sottorighe _+si / VERB+PRON` (9), `principale _ / VERB+PRON; sottorighe _+la / VERB+PRON` (3), `principale _ / VERB+PRON; sottorighe _+ti / VERB+PRON` (2), `principale _ / VERB+PRON+PRON; sottorighe _+si+lo / VERB+PRON+PRON` (2) |
| riga a/b senza riga principale           | 18    | 2    |                                                                                                                                                                                                                                                                 |
| lemma x con UPOS diverso da X            | 12    | 1    | `PROPN` (12)                                                                                                                                                                                                                                                    |

## 2. Stessa forma e UPOS, lemmi diversi

Il confronto ignora le maiuscole nella forma ed esclude sottorighe, `X`, `NVB` e righe con `code_variation`.

- **A:** i lemmi differiscono anche solo per le maiuscole (UPOS diverso da PROPN).
- **B:** almeno un lemma compare al massimo 5 volte e in non più del 5% dei casi.
- **C:** distribuzione non sbilanciata, oppure gruppo troppo piccolo per le soglie di B. Può essere ambiguità legittima, errore sistematico o un caso 1 contro 1.

In `occorrenze.csv` ci sono le occorrenze con lemma non prevalente (per B solo le varianti rare). Il lemma prevalente non è per forza quello giusto.

### A - solo maiuscole (9 coppie)

| Forma        | UPOS | Totale | Lemmi (occorrenze)             |
| ------------ | ---- | ------ | ------------------------------ |
| `italiano`   | NOUN | 107    | `italiano` 106, `Italiano` 1   |
| `sud`        | NOUN | 20     | `sud` 18, `Sud` 2              |
| `parkinson`  | NOUN | 14     | `parkinson` 13, `Parkinson` 1  |
| `nord`       | NOUN | 10     | `nord` 9, `Nord` 1             |
| `natale`     | ADJ  | 9      | `natale` 8, `Natale` 1         |
| `huntington` | NOUN | 7      | `huntington` 5, `Huntington` 2 |
| `ottocento`  | NOUN | 7      | `ottocento` 6, `Ottocento` 1   |
| `torino`     | NOUN | 5      | `torino` 4, `Torino` 1         |
| `sesamo`     | NOUN | 4      | `sesamo` 3, `Sesamo` 1         |

### B - variante rara (50 coppie)

| Forma        | UPOS  | Totale | Lemmi (occorrenze)                        |
| ------------ | ----- | ------ | ----------------------------------------- |
| `ho`         | AUX   | 1076   | `avere` 1075, `ho` 1                      |
| `po'`        | ADV   | 552    | `poco` 541, `poi` 8, `po'` 3              |
| `te`         | PRON  | 329    | `te` 183, `ti` 141, `tu` 5                |
| `qua`        | ADV   | 297    | `qua` 296, `quo` 1                        |
| `d'`         | ADP   | 265    | `di` 255, `da` 6, `d'` 4                  |
| `visto`      | VERB  | 262    | `vedere` 259, `visto` 3                   |
| `ad`         | ADP   | 242    | `a` 238, `ad` 4                           |
| `tutti`      | DET   | 207    | `tutto` 202, `tutti` 5                    |
| `devi`       | AUX   | 179    | `dovere` 178, `devi` 1                    |
| `fatto`      | NOUN  | 170    | `fatto` 169, `fare` 1                     |
| `stato`      | AUX   | 151    | `essere` 148, `stare` 3                   |
| `lingue`     | NOUN  | 123    | `lingua` 122, `lingue` 1                  |
| `quest'`     | DET   | 101    | `questo` 98, `quest'` 3                   |
| `qual`       | PRON  | 96     | `quale` 88, `qual` 6, `lo` 2              |
| `sto`        | AUX   | 95     | `stare` 93, `essere` 2                    |
| `stata`      | AUX   | 89     | `essere` 88, `stare` 1                    |
| `parlato`    | VERB  | 86     | `parlare` 84, `parlato` 2                 |
| `studenti`   | NOUN  | 83     | `studente` 79, `studenti` 2, `studento` 2 |
| `stato`      | VERB  | 82     | `essere` 81, `stato` 1                    |
| `amici`      | NOUN  | 68     | `amico` 66, `amici` 2                     |
| `sto`        | VERB  | 57     | `stare` 56, `ndere` 1                     |
| `quali`      | PRON  | 52     | `quale` 50, `quali` 2                     |
| `scusa`      | VERB  | 51     | `scusare` 50, `scusa` 1                   |
| `alcune`     | DET   | 49     | `alcuno` 46, `alcune` 2, `alcuna` 1       |
| `dati`       | NOUN  | 49     | `dato` 47, `dare` 2                       |
| `grazie`     | NOUN  | 47     | `grazie` 46, `grazia` 1                   |
| `scritto`    | NOUN  | 47     | `scritto` 46, `scrivere` 1                |
| `rossi`      | PROPN | 46     | `Rossi` 45, `rosso` 1                     |
| `seconda`    | ADJ   | 45     | `secondo` 43, `seconda` 2                 |
| `venti`      | NUM   | 45     | `venti` 44, `vente` 1                     |
| `sta`        | DET   | 43     | `questo` 34, `questa` 4, `sto` 3, `sta` 2 |
| `ultima`     | ADJ   | 43     | `ultimo` 42, `ultima` 1                   |
| `zona`       | NOUN  | 41     | `zona` 39, `zonare` 1, `zono` 1           |
| `riguarda`   | VERB  | 38     | `riguardare` 37, `riguarda` 1             |
| `unica`      | ADJ   | 35     | `unico` 34, `unica` 1                     |
| `mente`      | NOUN  | 33     | `mente` 32, `menta` 1                     |
| `stato`      | NOUN  | 33     | `stato` 32, `essere` 1                    |
| `studiato`   | VERB  | 32     | `studiare` 31, `studiato` 1               |
| `pagine`     | NOUN  | 30     | `pagina` 29, `pagine` 1                   |
| `so'`        | AUX   | 30     | `essere` 29, `sono` 1                     |
| `sola`       | ADJ   | 29     | `solo` 28, `sola` 1                       |
| `sala`       | NOUN  | 28     | `sala` 27, `salare` 1                     |
| `vari`       | ADJ   | 27     | `vario` 26, `varo` 1                      |
| `stanno`     | AUX   | 25     | `stare` 24, `essere` 1                    |
| `com'`       | ADV   | 24     | `come` 23, `com'` 1                       |
| `quanti`     | PRON  | 24     | `quanto` 23, `quanti` 1                   |
| `classica`   | ADJ   | 22     | `classico` 21, `classica` 1               |
| `scritta`    | ADJ   | 20     | `scritto` 18, `scritta` 1, `scrivere` 1   |
| `so'`        | VERB  | 20     | `essere` 19, `sapere` 1                   |
| `tantissimo` | ADV   | 20     | `tanto` 17, `tantissimo` 2, `tante` 1     |

### C - da valutare (353 coppie)

| Forma             | UPOS  | Totale | Lemmi (occorrenze)                                 |
| ----------------- | ----- | ------ | -------------------------------------------------- |
| `me`              | PRON  | 804    | `me` 583, `mi` 221                                 |
| `l'`              | PRON  | 630    | `lo` 600, `la` 30                                  |
| `cosa`            | NOUN  | 622    | `cosa` 616, `coso` 6                               |
| `so`              | VERB  | 599    | `sapere` 592, `essere` 7                           |
| `tutti`           | PRON  | 308    | `tutto` 288, `tutti` 20                            |
| `mhmh`            | INTJ  | 213    | `mhmh` 188, `mh` 25                                |
| `prima`           | ADJ   | 160    | `primo` 153, `prima` 7                             |
| `tutta`           | DET   | 159    | `tutto` 147, `tutta` 12                            |
| `volte`           | NOUN  | 141    | `volta` 106, `volte` 35                            |
| `se`              | PRON  | 114    | `si` 79, `se` 35                                   |
| `una`             | PRON  | 112    | `uno` 103, `una` 9                                 |
| `media`           | NOUN  | 97     | `media` 89, `medio` 8                              |
| `cos'`            | PRON  | 92     | `cosa` 59, `cos'` 33                               |
| `fa`              | ADV   | 70     | `fa` 57, `fare` 13                                 |
| `dei`             | DET   | 68     | `dei` 38, `del` 30                                 |
| `sia`             | CCONJ | 63     | `sia` 50, `essere` 13                              |
| `de`              | ADP   | 58     | `di` 48, `de` 10                                   |
| `piccola`         | ADJ   | 54     | `piccolo` 47, `piccola` 7                          |
| `stata`           | VERB  | 50     | `essere` 46, `stare` 4                             |
| `stiamo`          | AUX   | 49     | `stare` 43, `essere` 6                             |
| `quelle`          | DET   | 44     | `quello` 31, `quelle` 13                           |
| `ragazza`         | NOUN  | 42     | `ragazzo` 32, `ragazza` 10                         |
| `po'`             | NOUN  | 41     | `poco` 23, `po'` 18                                |
| `mezza`           | ADJ   | 40     | `mezzo` 37, `mezza` 3                              |
| `posti`           | NOUN  | 38     | `posto` 35, `posta` 3                              |
| `tutte`           | PRON  | 35     | `tutto` 30, `tutte` 5                              |
| `san`             | ADJ   | 34     | `santo` 30, `san` 4                                |
| `nessun`          | DET   | 33     | `nessuno` 26, `nessun` 7                           |
| `parti`           | NOUN  | 33     | `parte` 31, `parto` 2                              |
| `nessuna`         | DET   | 31     | `nessuno` 20, `nessuna` 11                         |
| `state`           | AUX   | 30     | `essere` 20, `stare` 10                            |
| `sto`             | DET   | 30     | `questo` 22, `sto` 8                               |
| `lettere`         | NOUN  | 28     | `lettera` 24, `lettere` 4                          |
| `voglia`          | NOUN  | 28     | `voglia` 26, `volere` 2                            |
| `amica`           | NOUN  | 26     | `amica` 18, `amico` 8                              |
| `mando`           | VERB  | 26     | `mandare` 24, `mare` 2                             |
| `ragazze`         | NOUN  | 26     | `ragazza` 15, `ragazzo` 11                         |
| `maggior`         | ADJ   | 25     | `maggiore` 23, `maggior` 2                         |
| `mammà`           | NOUN  | 24     | `mammà` 22, `mamma` 2                              |
| `brava`           | ADJ   | 23     | `bravo` 20, `brava` 3                              |
| `massa`           | NOUN  | 23     | `massa` 21, `ma` 2                                 |
| `nonna`           | NOUN  | 23     | `nonno` 13, `nonna` 10                             |
| `paesi`           | NOUN  | 23     | `paese` 21, `paesi` 2                              |
| `sè`              | PRON  | 22     | `sè` 16, `sé` 6                                    |
| `libera`          | ADJ   | 21     | `libero` 18, `libera` 3                            |
| `provato`         | VERB  | 21     | `provare` 19, `provato` 2                          |
| `casino`          | NOUN  | 20     | `casino` 17, `caso` 3                              |
| `quali`           | DET   | 20     | `quale` 17, `quali` 3                              |
| `caratteristiche` | NOUN  | 19     | `caratteristica` 17, `caratteristico` 2            |
| `san`             | NOUN  | 19     | `santo` 17, `san` 2                                |
| `data`            | NOUN  | 18     | `data` 17, `dato` 1                                |
| `parentesi`       | NOUN  | 18     | `parentesi` 17, `parentendere` 1                   |
| `una`             | NUM   | 18     | `uno` 17, `una` 1                                  |
| `carino`          | ADJ   | 17     | `carino` 16, `caro` 1                              |
| `cucina`          | NOUN  | 17     | `cucina` 16, `cucinare` 1                          |
| `esse`            | NOUN  | 17     | `esse` 16, `SMS` 1                                 |
| `linguistica`     | ADJ   | 17     | `linguistico` 16, `linguistica` 1                  |
| `successo`        | VERB  | 17     | `succedere` 11, `successo` 6                       |
| `bici`            | NOUN  | 16     | `bicicletta` 12, `bici` 4                          |
| `porto`           | VERB  | 16     | `portare` 15, `porgere` 1                          |
| `pochino`         | NOUN  | 15     | `pochino` 14, `poco` 1                             |
| `degli`           | DET   | 14     | `del` 8, `degli` 6                                 |
| `mezz'`           | ADJ   | 14     | `mezzo` 13, `mezza` 1                              |
| `vieni`           | VERB  | 14     | `venire` 12, `andare` 1, `vieni` 1                 |
| `vivi`            | VERB  | 14     | `vivere` 13, `vivo` 1                              |
| `@nomeluogo`      | PROPN | 13     | `x` 7, `[PLACE]` 3, `@nomeluogo` 2, `PLACE_NAME` 1 |
| `abito`           | VERB  | 13     | `abitare` 12, `abito` 1                            |
| `aspetti`         | VERB  | 13     | `aspettare` 9, `aspettere` 4                       |
| `carina`          | ADJ   | 13     | `carino` 7, `carina` 4, `cara` 2                   |
| `malissimo`       | ADV   | 13     | `male` 12, `malo` 1                                |
| `opere`           | NOUN  | 13     | `opera` 10, `opere` 3                              |
| `rossa`           | ADJ   | 13     | `rosso` 12, `rossa` 1                              |
| `signore`         | NOUN  | 13     | `signore` 12, `signora` 1                          |
| `state`           | VERB  | 13     | `essere` 9, `stare` 4                              |
| `chiuso`          | VERB  | 12     | `chiudere` 10, `chiuso` 2                          |
| `pochino`         | ADV   | 12     | `pochino` 6, `poco` 6                              |
| `seconda`         | NUM   | 12     | `secondo` 11, `seconda` 1                          |
| `singola`         | ADJ   | 12     | `singolo` 10, `singola` 2                          |
| `ste`             | DET   | 12     | `questo` 7, `sto` 3, `queste` 1, `ste` 1           |
| `ta`              | INTJ  | 12     | `ta` 8, `to` 4                                     |
| `tedesca`         | ADJ   | 12     | `tedesco` 11, `tedesca` 1                          |
| `carino`          | NOUN  | 11     | `caro` 6, `carino` 5                               |
| `fame`            | NOUN  | 11     | `fame` 10, `fama` 1                                |
| `legata`          | VERB  | 11     | `legare` 10, `legato` 1                            |
| `logica`          | NOUN  | 11     | `logica` 10, `logico` 1                            |
| `mezzi`           | NOUN  | 11     | `mezzo` 8, `mezzi` 3                               |
| `parlata`         | ADJ   | 11     | `parlato` 8, `parlare` 3                           |
| `svizzera`        | PROPN | 11     | `Svizzera` 10, `Svizzero` 1                        |
| `tante`           | ADJ   | 11     | `tanto` 9, `tante` 2                               |
| `triumphator`     | PROPN | 11     | `Triumphator` 9, `Triumphatore` 2                  |
| `ascolto`         | NOUN  | 10     | `ascolto` 9, `ascoltare` 1                         |
| `file`            | NOUN  | 10     | `file` 9, `fila` 1                                 |
| `neanch'`         | ADV   | 10     | `neanche` 9, `neanch'` 1                           |
| `perso`           | VERB  | 10     | `perdere` 9, `prendere` 1                          |
| `po'`             | ADJ   | 10     | `poco` 5, `porco` 4, `po'` 1                       |
| `prof`            | NOUN  | 10     | `prof` 9, `professore` 1                           |
| `ragazzini`       | NOUN  | 10     | `ragazzo` 9, `ragazzino` 1                         |
| `seguito`         | VERB  | 10     | `seguire` 9, `seguere` 1                           |
| `signora`         | NOUN  | 10     | `signora` 5, `signore` 5                           |
| `stavamo`         | AUX   | 10     | `stare` 9, `essere` 1                              |
| `sti`             | DET   | 10     | `questo` 9, `questi` 1                             |
| `stranieri`       | NOUN  | 10     | `straniero` 8, `straniere` 2                       |
| `terza`           | ADJ   | 10     | `terzo` 9, `terza` 1                               |
| `'sta`            | DET   | 9      | `questo` 7, `questa` 2                             |
| `coinquilina`     | NOUN  | 9      | `coinquilina` 5, `coinquilino` 4                   |
| `ottima`          | ADJ   | 9      | `ottimo` 8, `buono` 1                              |
| `parlato`         | ADJ   | 9      | `parlato` 5, `parlare` 4                           |
| `porca`           | ADJ   | 9      | `porca` 5, `porco` 4                               |
| `quant'`          | PRON  | 9      | `quanto` 8, `quant'` 1                             |
| `tipa`            | NOUN  | 9      | `tipo` 8, `tipa` 1                                 |
| `tutta`           | PRON  | 9      | `tutto` 8, `tutta` 1                               |
| `vivo`            | ADJ   | 9      | `vivo` 8, `vivere` 1                               |
| `alcune`          | PRON  | 8      | `alcuno` 7, `alcune` 1                             |
| `aperte`          | ADJ   | 8      | `aperto` 7, `aprire` 1                             |
| `chiusa`          | ADJ   | 8      | `chiuso` 5, `chiudere` 3                           |
| `morti`           | NOUN  | 8      | `morto` 6, `morte` 2                               |
| `offre`           | VERB  | 8      | `offrire` 7, `offre` 1                             |
| `raga`            | NOUN  | 8      | `ragazzo` 6, `raga` 2                              |
| `retorica`        | NOUN  | 8      | `retorica` 7, `retorico` 1                         |
| `sale`            | NOUN  | 8      | `sale` 7, `sala` 1                                 |
| `specifica`       | ADJ   | 8      | `specifica` 5, `specifico` 3                       |
| `tecnica`         | NOUN  | 8      | `tecnica` 6, `tecnico` 2                           |
| `tirato`          | VERB  | 8      | `tirare` 7, `tirato` 1                             |
| `tutti`           | ADJ   | 8      | `tutto` 7, `tutti` 1                               |
| `viva`            | ADJ   | 8      | `viva` 4, `vivo` 4                                 |
| `@nomepaese`      | PROPN | 7      | `[PLACE]` 4, `x` 3                                 |
| `capite`          | NOUN  | 7      | `capita` 5, `capire` 2                             |
| `coinquiline`     | NOUN  | 7      | `coinquilina` 3, `coinquilino` 3, `coinquile` 1    |
| `croniche`        | ADJ   | 7      | `cronico` 6, `croniche` 1                          |
| `diamo`           | VERB  | 7      | `dire` 4, `dare` 3                                 |
| `era`             | NOUN  | 7      | `era` 6, `ero` 1                                   |
| `insegna`         | VERB  | 7      | `insegnare` 5, `insegna` 2                         |
| `italiani`        | ADJ   | 7      | `italiano` 6, `italiani` 1                         |
| `logica`          | ADJ   | 7      | `logico` 6, `logica` 1                             |
| `persa`           | VERB  | 7      | `perdere` 6, `persa` 1                             |
| `socci`           | ADJ   | 7      | `soccio` 6, `socce` 1                              |
| `sta`             | ADJ   | 7      | `questo` 5, `sta` 2                                |
| `s~`              | PRON  | 7      | `si` 6, `se` 1                                     |
| `ultime`          | ADJ   | 7      | `ultimo` 4, `ultime` 3                             |
| `zia`             | NOUN  | 7      | `zia` 6, `zio` 1                                   |
| `amiche`          | NOUN  | 6      | `amico` 4, `amica` 2                               |
| `bellissimi`      | ADJ   | 6      | `bello` 5, `belle` 1                               |
| `cugina`          | NOUN  | 6      | `cugina` 3, `cugino` 3                             |
| `distante`        | ADJ   | 6      | `distante` 4, `distare` 2                          |
| `dolci`           | NOUN  | 6      | `dolce` 3, `dolci` 3                               |
| `eran`            | ADJ   | 6      | `erande` 5, `eran` 1                               |
| `leggi`           | VERB  | 6      | `leggere` 4, `legge` 2                             |
| `massima`         | ADJ   | 6      | `massimo` 5, `massima` 1                           |
| `montagne`        | NOUN  | 6      | `montagna` 5, `montagne` 1                         |
| `san`             | PROPN | 6      | `San` 5, `Santo` 1                                 |
| `santa`           | PROPN | 6      | `Santa` 5, `Santo` 1                               |
| `sequenti`        | NOUN  | 6      | `sequente` 5, `sequento` 1                         |
| `si`              | ADV   | 6      | `si` 3, `sì` 3                                     |
| `so`              | AUX   | 6      | `essere` 4, `sapere` 2                             |
| `statistica`      | ADJ   | 6      | `statistico` 4, `statistica` 2                     |
| `allegra`         | ADJ   | 5      | `allegro` 4, `allegra` 1                           |
| `alternative`     | ADJ   | 5      | `alternativo` 4, `alternativa` 1                   |
| `apostolica`      | PROPN | 5      | `Apostolica` 4, `Apostolico` 1                     |
| `chiusa`          | VERB  | 5      | `chiudere` 4, `chiuso` 1                           |
| `doppia`          | NOUN  | 5      | `doppia` 4, `doppio` 1                             |
| `essa`            | PRON  | 5      | `essa` 3, `esso` 2                                 |
| `fa`              | ADP   | 5      | `fa` 4, `fare` 1                                   |
| `figlia`          | NOUN  | 5      | `figlio` 3, `figlia` 2                             |
| `frequentante`    | ADJ   | 5      | `frequentante` 4, `frequentare` 1                  |
| `integrata`       | ADJ   | 5      | `integrato` 4, `integrare` 1                       |
| `mollo`           | ADJ   | 5      | `molle` 4, `mollo` 1                               |
| `orecchie`        | NOUN  | 5      | `orecchio` 4, `orecchia` 1                         |
| `partito`         | VERB  | 5      | `partire` 4, `partito` 1                           |
| `passano`         | VERB  | 5      | `passare` 4, `passire` 1                           |
| `patria`          | NOUN  | 5      | `patria` 4, `patrio` 1                             |
| `piccolino`       | ADJ   | 5      | `piccolino` 4, `piccolo` 1                         |
| `quanta`          | DET   | 5      | `quanta` 4, `quanto` 1                             |
| `quarti`          | ADJ   | 5      | `quarto` 4, `quarte` 1                             |
| `son`             | NOUN  | 5      | `son` 4, `essere` 1                                |
| `stiam`           | AUX   | 5      | `stare` 4, `essere` 1                              |
| `venne`           | VERB  | 5      | `venire` 4, `venere` 1                             |
| `villetta`        | NOUN  | 5      | `villetta` 4, `villa` 1                            |
| `'sti`            | DET   | 4      | `questo` 3, `questi` 1                             |
| `africana`        | ADJ   | 4      | `africano` 3, `africana` 1                         |
| `cattiva`         | ADJ   | 4      | `cattivo` 3, `cattiva` 1                           |
| `cioccolata`      | NOUN  | 4      | `cioccolato` 3, `cioccolata` 1                     |
| `co`              | ADP   | 4      | `co` 2, `con` 2                                    |
| `colorati`        | ADJ   | 4      | `colorato` 3, `colorare` 1                         |
| `conti`           | VERB  | 4      | `contare` 3, `conti` 1                             |
| `convinto`        | VERB  | 4      | `convincere` 3, `convinto` 1                       |
| `co~`             | VERB  | 4      | `corrispondere` 3, `contribuire` 1                 |
| `de`              | PROPN | 4      | `de` 3, `De` 1                                     |
| `dritta`          | ADJ   | 4      | `dritta` 2, `dritto` 2                             |
| `fermi`           | ADJ   | 4      | `fermare` 2, `fermo` 2                             |
| `fidanzata`       | NOUN  | 4      | `fidanzato` 3, `fidanzata` 1                       |
| `hai`             | ADV   | 4      | `hai` 3, `avere` 1                                 |
| `indigene`        | ADJ   | 4      | `indigeno` 3, `indigena` 1                         |
| `malissimo`       | ADJ   | 4      | `male` 3, `malo` 1                                 |
| `messer`          | NOUN  | 4      | `messer` 3, `messere` 1                            |
| `mezza`           | NOUN  | 4      | `mezza` 2, `mezzo` 2                               |
| `mhmhmh`          | INTJ  | 4      | `mh` 2, `mhmhmh` 2                                 |
| `mo`              | NOUN  | 4      | `mo` 3, `modo` 1                                   |
| `morta`           | ADJ   | 4      | `morto` 3, `morte` 1                               |
| `partita`         | NOUN  | 4      | `partita` 3, `partire` 1                           |
| `patatine`        | NOUN  | 4      | `patatina` 3, `patata` 1                           |
| `pesante`         | ADJ   | 4      | `pesante` 3, `pesare` 1                            |
| `poche`           | PRON  | 4      | `poco` 3, `poche` 1                                |
| `proprietaria`    | NOUN  | 4      | `proprietario` 3, `proprietaria` 1                 |
| `qua`             | PRON  | 4      | `quo` 2, `qua` 1, `questa` 1                       |
| `qual`            | ADV   | 4      | `quale` 3, `qual` 1                                |
| `racconti`        | NOUN  | 4      | `racconte` 2, `racconto` 2                         |
| `sordi`           | NOUN  | 4      | `sordo` 3, `sordio` 1                              |
| `sposo`           | VERB  | 4      | `sposare` 3, `sposo` 1                             |
| `sti`             | ADJ   | 4      | `questo` 3, `sto` 1                                |
| `s~`              | VERB  | 4      | `essere` 2, `sapere` 1, `studiare` 1               |
| `tali`            | ADJ   | 4      | `tale` 2, `tali` 2                                 |
| `tot`             | NOUN  | 4      | `tot` 3, `totale` 1                                |
| `villette`        | NOUN  | 4      | `villetta` 3, `villa` 1                            |
| `adatto`          | ADJ   | 3      | `adatto` 2, `adattare` 1                           |
| `american`        | ADJ   | 3      | `american` 2, `americanto` 1                       |
| `americana`       | ADJ   | 3      | `americano` 2, `americana` 1                       |
| `attimino`        | NOUN  | 3      | `attimino` 2, `attimo` 1                           |
| `a~`              | NOUN  | 3      | `anno` 2, `arte` 1                                 |
| `bambine`         | NOUN  | 3      | `bambino` 2, `bambina` 1                           |
| `basato`          | VERB  | 3      | `basare` 2, `basato` 1                             |
| `bellina`         | ADJ   | 3      | `bellino` 2, `bella` 1                             |
| `botta`           | NOUN  | 3      | `botta` 2, `botto` 1                               |
| `calorio`         | PROPN | 3      | `Caloriu` 2, `Calorio` 1                           |
| `carine`          | ADJ   | 3      | `carino` 2, `carina` 1                             |
| `cattolica`       | ADJ   | 3      | `cattolico` 2, `cattolica` 1                       |
| `celeste`         | ADJ   | 3      | `celeste` 2, `celesto` 1                           |
| `costante`        | ADJ   | 3      | `costante` 2, `costare` 1                          |
| `co~`             | ADV   | 3      | `come` 2, `contemporaneamente` 1                   |
| `della`           | DET   | 3      | `del` 2, `della` 1                                 |
| `dintorni`        | NOUN  | 3      | `dintorno` 2, `dintorni` 1                         |
| `elevato`         | ADJ   | 3      | `elevato` 2, `elevare` 1                           |
| `fin`             | ADP   | 3      | `fino` 2, `fin` 1                                  |
| `francesca`       | PROPN | 3      | `Francesco` 2, `Francesca` 1                       |
| `f~`              | NOUN  | 3      | `frase` 2, `futuro` 1                              |
| `gattini`         | NOUN  | 3      | `gattino` 2, `gattini` 1                           |
| `guardate`        | NOUN  | 3      | `guardata` 2, `guardare` 1                         |
| `immagino`        | NOUN  | 3      | `immagino` 2, `immaginare` 1                       |
| `indoeuropea`     | ADJ   | 3      | `indoeuropea` 2, `indoeuropeo` 1                   |
| `innamorata`      | ADJ   | 3      | `innamorato` 2, `innamorare` 1                     |
| `l~`              | PRON  | 3      | `lei` 1, `lo` 1, `loro` 1                          |
| `maiuscola`       | ADJ   | 3      | `maiuscolo` 2, `maiuscola` 1                       |
| `massima`         | NOUN  | 3      | `massima` 2, `massimo` 1                           |
| `metropolitana`   | ADJ   | 3      | `metropolitano` 2, `metropolitana` 1               |
| `me~`             | NOUN  | 3      | `memorizzazione` 1, `mercoledì` 1, `mezzo` 1       |
| `monti`           | NOUN  | 3      | `monti` 2, `monte` 1                               |
| `mura`            | NOUN  | 3      | `mura` 2, `muro` 1                                 |
| `nietzsche`       | PROPN | 3      | `Nietzsche` 2, `Nietzesche` 1                      |
| `noodles`         | NOUN  | 3      | `noodle` 2, `noodles` 1                            |
| `paesino`         | NOUN  | 3      | `paesino` 2, `paese` 1                             |
| `prenessa`        | ADJ   | 3      | `prenesso` 2, `prenessa` 1                         |
| `quanta`          | PRON  | 3      | `quanto` 2, `quanta` 1                             |
| `ri~`             | VERB  | 3      | `ricondurre` 1, `ridere` 1, `ritornare` 1          |
| `russa`           | ADJ   | 3      | `russa` 2, `russo` 1                               |
| `russell`         | PROPN | 3      | `Russel` 2, `Russell` 1                            |
| `sai`             | NOUN  | 3      | `saio` 2, `sai` 1                                  |
| `sole`            | ADJ   | 3      | `solo` 2, `sole` 1                                 |
| `sperduto`        | ADJ   | 3      | `sperduto` 2, `sperdere` 1                         |
| `spinto`          | VERB  | 3      | `spingere` 2, `spinto` 1                           |
| `sta`             | PRON  | 3      | `questa` 2, `questo` 1                             |
| `stampato`        | VERB  | 3      | `stampare` 2, `stampato` 1                         |
| `ste`             | PROPN | 3      | `Ste` 2, `Stefano` 1                               |
| `subsahariana`    | ADJ   | 3      | `subsahariana` 2, `subsahariano` 1                 |
| `vabbe`           | INTJ  | 3      | `vabbè` 2, `vabbe` 1                               |
| `vie`             | NOUN  | 3      | `via` 2, `vie` 1                                   |
| `abiti`           | VERB  | 2      | `abitare` 1, `abito` 1                             |
| `ahh`             | INTJ  | 2      | `ah` 1, `ahh` 1                                    |
| `altissima`       | ADJ   | 2      | `altissimo` 1, `alto` 1                            |
| `attraversato`    | VERB  | 2      | `attraversare` 1, `attraversato` 1                 |
| `attrici`         | ADJ   | 2      | `attore` 1, `attrico` 1                            |
| `automatica`      | ADJ   | 2      | `automatica` 1, `automatico` 1                     |
| `bellino`         | ADJ   | 2      | `bellino` 1, `bello` 1                             |
| `cappella`        | NOUN  | 2      | `cappella` 1, `cappello` 1                         |
| `carica`          | ADJ   | 2      | `carica` 1, `carico` 1                             |
| `cavoli`          | NOUN  | 2      | `cavole` 1, `cavolo` 1                             |
| `ciascuna`        | PRON  | 2      | `ciascuna` 1, `ciascuno` 1                         |
| `cieca`           | ADJ   | 2      | `cieca` 1, `cieco` 1                               |
| `compagna`        | NOUN  | 2      | `compagna` 1, `compagno` 1                         |
| `concentro`       | ADJ   | 2      | `concentrare` 1, `concentro` 1                     |
| `controllato`     | VERB  | 2      | `controllare` 1, `controllato` 1                   |
| `cor~`            | NOUN  | 2      | `corso` 1, `cortesia` 1                            |
| `cotta`           | ADJ   | 2      | `cotta` 1, `cotto` 1                               |
| `crescente`       | ADJ   | 2      | `crescente` 1, `crescere` 1                        |
| `cr~`             | VERB  | 2      | `creare` 1, `credere` 1                            |
| `diciott'`        | NUM   | 2      | `diciotta` 1, `diciotto` 1                         |
| `doppie`          | NOUN  | 2      | `doppia` 1, `doppie` 1                             |
| `d~`              | ADJ   | 2      | `definito` 1, `determinativo` 1                    |
| `eddie`           | NOUN  | 2      | `eddia` 1, `eddie` 1                               |
| `effetivamente`   | ADV   | 2      | `effetivamente` 1, `effettivamente` 1              |
| `esperta`         | NOUN  | 2      | `esperta` 1, `esperto` 1                           |
| `esseoesse`       | NOUN  | 2      | `S.O.S.` 1, `SOS` 1                                |
| `et`              | CCONJ | 2      | `e` 1, `et` 1                                      |
| `gio~`            | NOUN  | 2      | `gioia` 1, `giorno` 1                              |
| `giugiù`          | PROPN | 2      | `Giuggiù` 1, `Giugiù` 1                            |
| `gran`            | PROPN | 2      | `Gran` 1, `Grande` 1                               |
| `guadagnato`      | VERB  | 2      | `guadagnare` 1, `guadagnato` 1                     |
| `indoeuropee`     | ADJ   | 2      | `indoeuropea` 1, `indoeuropeo` 1                   |
| `inizi`           | NOUN  | 2      | `inizio` 1, `inizo` 1                              |
| `interessa`       | NOUN  | 2      | `intere` 1, `interessa` 1                          |
| `lancia`          | NOUN  | 2      | `lancia` 1, `lancio` 1                             |
| `legata`          | ADJ   | 2      | `legare` 1, `legato` 1                             |
| `mangi`           | NOUN  | 2      | `mangiare` 1, `mangio` 1                           |
| `menu`            | NOUN  | 2      | `menu` 1, `menù` 1                                 |
| `mon~`            | NOUN  | 2      | `mondo` 1, `montagna` 1                            |
| `mostro`          | VERB  | 2      | `mostrare` 1, `mostro` 1                           |
| `muta`            | VERB  | 2      | `mere` 1, `mutare` 1                               |
| `nordica`         | ADJ   | 2      | `nordica` 1, `nordico` 1                           |
| `paghi`           | NOUN  | 2      | `paga` 1, `pago` 1                                 |
| `pe`              | NOUN  | 2      | `pa` 1, `pe` 1                                     |
| `perso`           | ADJ   | 2      | `perdere` 1, `perso` 1                             |
| `pezzettino`      | NOUN  | 2      | `pezzettino` 1, `pezzo` 1                          |
| `pezzetto`        | NOUN  | 2      | `pezzetto` 1, `pezzo` 1                            |
| `pe~`             | NOUN  | 2      | `penna` 1, `peruviano` 1                           |
| `piazzetta`       | NOUN  | 2      | `piazza` 1, `piazzetta` 1                          |
| `poveretto`       | VERB  | 2      | `povereggere` 1, `poverettere` 1                   |
| `poverina`        | ADJ   | 2      | `poverina` 1, `poverino` 1                         |
| `po~`             | NOUN  | 2      | `possibilità` 1, `posto` 1                         |
| `po~`             | VERB  | 2      | `posso` 1, `potere` 1                              |
| `presento`        | VERB  | 2      | `presentare` 1, `presentire` 1                     |
| `proteazoma`      | NOUN  | 2      | `proteasoma` 1, `proteazoma` 1                     |
| `pro~`            | ADV   | 2      | `probabilmente` 1, `proprio` 1                     |
| `puntine`         | NOUN  | 2      | `puntina` 1, `puntino` 1                           |
| `p~`              | ADV   | 2      | `più` 1, `proprio` 1                               |
| `quindicimila`    | NUM   | 2      | `quindicimila` 1, `quindicimilare` 1               |
| `ragazzi`         | VERB  | 2      | `ragazzare` 1, `ragazzo` 1                         |
| `riservato`       | ADJ   | 2      | `riservare` 1, `riservato` 1                       |
| `ritrea`          | PROPN | 2      | `Eritrea` 1, `Ritrea` 1                            |
| `ri~`             | NOUN  | 2      | `riallocazione` 1, `ricognizione` 1                |
| `scalinata`       | NOUN  | 2      | `scalinare` 1, `scalinata` 1                       |
| `scatoletta`      | NOUN  | 2      | `scatola` 1, `scatoletta` 1                        |
| `scocci`          | ADJ   | 2      | `scocce` 1, `scoccio` 1                            |
| `scrissero`       | VERB  | 2      | `scrissero` 1, `scrivere` 1                        |
| `scritte`         | ADJ   | 2      | `scrittere` 1, `scritto` 1                         |
| `settantasei`     | NUM   | 2      | `sessantasei` 1, `settantasei` 1                   |
| `sinistra`        | ADJ   | 2      | `sinistra` 1, `sinistro` 1                         |
| `sovrappongono`   | VERB  | 2      | `sovrapponere` 1, `sovrapporre` 1                  |
| `spegne`          | NOUN  | 2      | `spegna` 1, `spegnere` 1                           |
| `spero`           | NOUN  | 2      | `sperare` 1, `spero` 1                             |
| `sposata`         | ADJ   | 2      | `sposata` 1, `sposato` 1                           |
| `spostato`        | VERB  | 2      | `spostare` 1, `spostato` 1                         |
| `stampati`        | ADJ   | 2      | `stampare` 1, `stampato` 1                         |
| `stronze`         | NOUN  | 2      | `stronza` 1, `stronzo` 1                           |
| `sveglia`         | ADJ   | 2      | `sveglia` 1, `sveglio` 1                           |
| `tavolino`        | NOUN  | 2      | `tavolino` 1, `tavolo` 1                           |
| `taylor`          | ADJ   | 2      | `taylor` 1, `taylore` 1                            |
| `tedesca`         | NOUN  | 2      | `tedesca` 1, `tedesco` 1                           |
| `trovi`           | NOUN  | 2      | `trovare` 1, `trove` 1                             |
| `uni`             | PRON  | 2      | `università` 1, `uno` 1                            |
| `vai`             | NOUN  | 2      | `andare` 1, `vai` 1                                |
| `ve~`             | VERB  | 2      | `vedere` 1, `verificare` 1                         |
| `vivente`         | ADJ   | 2      | `vivente` 1, `vivere` 1                            |
| `vi~`             | NOUN  | 2      | `via` 1, `villa` 1                                 |
| `wojtyla`         | PROPN | 2      | `Wojtyla` 1, `Wojtyła` 1                           |
| `ye`              | INTJ  | 2      | `ya` 1, `ye` 1                                     |
