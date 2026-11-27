# Report delle incoerenze in `wip/`

Generato da `src/report_incoerenze.py`. Sono **segnalazioni**, non errori accertati.
File: 59. Righe: 301487. Occorrenze da controllare: [occorrenze.csv](occorrenze.csv).

## 1. Formato delle etichette

| Controllo | Righe | File | Valori più frequenti |
|---|---|---|---|
| lemma o UPOS vuoto | 1488 | 12 |  |
| lemma maiuscolo non PROPN | 164 | 29 | `L2 / NOUN` (19), `L2 / ADJ` (17), `Dark / ADJ` (10), `Fragmenta / NOUN` (9) |
| X con lemma diverso da x | 107 | 27 | `m` (7), `l` (7), `la` (3), `sub` (3) |
| sottorighe diverse dalla riga principale | 20 | 2 | `principale _ / VERB+PRON; sottorighe _+si / VERB+PRON` (9), `principale _ / VERB+PRON; sottorighe _+la / VERB+PRON` (3), `principale _ / VERB+PRON; sottorighe _+ti / VERB+PRON` (2), `principale _ / VERB+PRON+PRON; sottorighe _+si+lo / VERB+PRON+PRON` (2) |
| riga a/b senza riga principale | 18 | 2 |  |
| PROPN con lemma minuscolo | 5 | 4 | `de` (3), `the` (1), `al-Kitāb` (1) |

## 2. Stessa forma e UPOS, lemmi diversi

Il confronto ignora le maiuscole nella forma ed esclude sottorighe, `X`, `NVB` e righe con `code_variation`. Le coppie accettate a mano sono in [accettate.tsv](accettate.tsv).

- **A:** i lemmi differiscono anche solo per le maiuscole (UPOS diverso da PROPN).
- **B:** almeno un lemma compare al massimo 5 volte e in non più del 5% dei casi.
- **C:** distribuzione non sbilanciata, oppure gruppo troppo piccolo per le soglie di B. Può essere ambiguità legittima, errore sistematico o un caso 1 contro 1.

In `occorrenze.csv` ci sono le occorrenze con lemma non prevalente (per B solo le varianti rare). Il lemma prevalente non è per forza quello giusto.

### C - da valutare (69 coppie)

| Forma | UPOS | Totale | Lemmi (occorrenze) | Correzione |
|---|---|---|---|---|
| `parti` | NOUN | 33 | `parte` 31, `parto` 2 |  |
| `fame` | NOUN | 11 | `fame` 10, `fama` 1 |  |
| `file` | NOUN | 10 | `file` 9, `fila` 1 |  |
| `morti` | NOUN | 8 | `morto` 6, `morte` 2 |  |
| `sale` | NOUN | 8 | `sale` 7, `sala` 1 |  |
| `si` | ADV | 6 | `si` 3, `sì` 3 |  |
| `so` | AUX | 6 | `essere` 4, `sapere` 2 |  |
| `doppia` | NOUN | 5 | `doppia` 4, `doppio` 1 |  |
| `mezza` | NOUN | 4 | `mezza` 2, `mezzo` 2 |  |
| `mo` | NOUN | 4 | `mo` 3, `modo` 1 |  |
| `basato` | VERB | 3 | `basare` 2, `basato` 1 |  |
| `bellina` | ADJ | 3 | `bellino` 2, `bello` 1 |  |
| `botta` | NOUN | 3 | `botta` 2, `botto` 1 |  |
| `calorio` | PROPN | 3 | `Caloriu` 2, `Calorio` 1 |  |
| `celeste` | ADJ | 3 | `celeste` 2, `celesto` 1 |  |
| `costante` | ADJ | 3 | `costante` 2, `costare` 1 |  |
| `della` | DET | 3 | `del` 2, `della` 1 |  |
| `dintorni` | NOUN | 3 | `dintorno` 2, `dintorni` 1 |  |
| `elevato` | ADJ | 3 | `elevato` 2, `elevare` 1 |  |
| `fin` | ADP | 3 | `fino` 2, `fin` 1 |  |
| `francesca` | PROPN | 3 | `Francesco` 2, `Francesca` 1 |  |
| `guardate` | NOUN | 3 | `guardata` 2, `guardare` 1 |  |
| `immagino` | NOUN | 3 | `immagino` 2, `immaginare` 1 |  |
| `innamorata` | ADJ | 3 | `innamorato` 2, `innamorare` 1 |  |
| `massima` | NOUN | 3 | `massima` 2, `massimo` 1 |  |
| `monti` | NOUN | 3 | `monti` 2, `monte` 1 |  |
| `mura` | NOUN | 3 | `mura` 2, `muro` 1 |  |
| `nietzsche` | PROPN | 3 | `Nietzsche` 2, `Nietzesche` 1 |  |
| `noodles` | NOUN | 3 | `noodle` 2, `noodles` 1 |  |
| `paesino` | NOUN | 3 | `paesino` 2, `paese` 1 |  |
| `russell` | PROPN | 3 | `Russel` 2, `Russell` 1 |  |
| `sai` | NOUN | 3 | `saio` 2, `sai` 1 |  |
| `sole` | ADJ | 3 | `solo` 2, `sole` 1 |  |
| `sperduto` | ADJ | 3 | `sperduto` 2, `sperdere` 1 |  |
| `spinto` | VERB | 3 | `spingere` 2, `spinto` 1 |  |
| `stampato` | VERB | 3 | `stampare` 2, `stampato` 1 |  |
| `ste` | PROPN | 3 | `Ste` 2, `Stefano` 1 |  |
| `vabbe` | INTJ | 3 | `vabbè` 2, `vabbe` 1 |  |
| `vie` | NOUN | 3 | `via` 2, `vie` 1 |  |
| `abiti` | VERB | 2 | `abitare` 1, `abito` 1 |  |
| `ahh` | INTJ | 2 | `ah` 1, `ahh` 1 |  |
| `altissima` | ADJ | 2 | `altissimo` 1, `alto` 1 |  |
| `attraversato` | VERB | 2 | `attraversare` 1, `attraversato` 1 |  |
| `attrici` | ADJ | 2 | `attore` 1, `attrico` 1 |  |
| `bellino` | ADJ | 2 | `bellino` 1, `bello` 1 |  |
| `concentro` | ADJ | 2 | `concentrare` 1, `concentro` 1 |  |
| `crescente` | ADJ | 2 | `crescente` 1, `crescere` 1 |  |
| `eddie` | NOUN | 2 | `eddia` 1, `eddie` 1 |  |
| `esperta` | NOUN | 2 | `esperta` 1, `esperto` 1 |  |
| `esseoesse` | NOUN | 2 | `S.O.S.` 1, `SOS` 1 |  |
| `et` | CCONJ | 2 | `e` 1, `et` 1 |  |
| `interessa` | NOUN | 2 | `intere` 1, `interessa` 1 |  |
| `lancia` | NOUN | 2 | `lancia` 1, `lancio` 1 |  |
| `legata` | ADJ | 2 | `legare` 1, `legato` 1 |  |
| `mangi` | NOUN | 2 | `mangiare` 1, `mangio` 1 |  |
| `menu` | NOUN | 2 | `menu` 1, `menù` 1 |  |
| `mostro` | VERB | 2 | `mostrare` 1, `mostro` 1 |  |
| `muta` | VERB | 2 | `mere` 1, `mutare` 1 |  |
| `paghi` | NOUN | 2 | `paga` 1, `pago` 1 |  |
| `pe` | NOUN | 2 | `pa` 1, `pe` 1 |  |
| `piazzetta` | NOUN | 2 | `piazza` 1, `piazzetta` 1 |  |
| `poveretto` | VERB | 2 | `povereggere` 1, `poverettere` 1 |  |
| `presento` | VERB | 2 | `presentare` 1, `presentire` 1 |  |
| `proteazoma` | NOUN | 2 | `proteasoma` 1, `proteazoma` 1 |  |
| `puntine` | NOUN | 2 | `puntina` 1, `puntino` 1 |  |
| `quindicimila` | NUM | 2 | `quindicimila` 1, `quindicimilare` 1 |  |
| `ragazzi` | VERB | 2 | `ragazzare` 1, `ragazzo` 1 |  |
| `riservato` | ADJ | 2 | `riservare` 1, `riservato` 1 |  |
| `scalinata` | NOUN | 2 | `scalinare` 1, `scalinata` 1 |  |
