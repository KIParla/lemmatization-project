# Patch rifatte: cosa resta da decidere

Le patch sono rigenerate da `main`. Le posizioni (`prolongations`, `pace`, `guesses`, `overlaps`) sono calcolate dagli `span` di tutti i token delle unità modificate.
Parentesi e segni di chiusura che il CSV aveva perso sono stati ripristinati (commit `fix(wip)`), tranne dove mancano anche le parole.

**Prima di sostituire `dev` va deciso cosa fare delle parole della sezione 1.** Per ogni caso si può ascoltare l'audio ai tempi indicati; il testo precedente è anche su `https://search.corpuskiparla.it/corpus/conversations/<codice>_jefferson.html`.

## 1. Parole presenti su `main` e assenti nel risultato

`make_patch.py` considera cancellata ogni parola la cui riga manca nel CSV. L'elenco è ottenuto con un confronto automatico: non garantisce di trovare tutto (per esempio una parola ripetuta può risultare ancora presente).

### 1a. Righe che non sono in nessuna versione del CSV, senza una riscrittura evidente (21 unità, 52 parole)

Probabile perdita avvenuta prima del primo CSV: **da controllare per prime**.

| Conversazione | Unità | Parole assenti | Testo su `main` | Testo nuovo | Tempi su `main` |
|---|---|---|---|---|---|
| BOA1009 | 101 | `blu,` | `[i:l servi]zio dis~ studenti disabili e:: la: professoressa che adesso è in pensione blu,` | `[i:l servi]zio dis~ studenti disabili e:: la: professoressa che adesso è in pensione` | 234.616–241.401 |
| BOA1015 | 24 | `xx]?` | `quindi in totale quanti incontri quante [lezioni xx]?` | `quindi in totale quanti incontri quante [lezioni` | 46.636–50.085 |
| BOA3017 | 304 | `m:h` | `m:h` | **unità eliminata** | 467.349–468.149 |
| BOA3017 | 554 | `oh` | `oh` | **unità eliminata** | 806.834–807.904 |
| BOA3017 | 684 | `xxxxxxx?` | `xxxxxxx?` | **unità eliminata** | 1053.033–1054.503 |
| BOA3017 | 712 | `m:h` | `m:h` | **unità eliminata** | 1131.819–1132.555 |
| BOA3017 | 733 | `([eh no` | `([eh no che] xx)` | `xx)` | 1152.843–1153.725 |
| BOA3017 | 734 | `(cazzo)` | `x (cazzo)` | `x` | 1154.607–1155.234 |
| BOA3017 | 855 | `almeno è gratis` | `almeno è gratis` | **unità eliminata** | 1324.499–1325.457 |
| BOA3017 | 932 | `eh` | `eh` | **unità eliminata** | 1443.439–1443.981 |
| BOA3017 | 982 | `mh` | `mh` | **unità eliminata** | 1559.152–1559.81 |
| BOA3017 | 1102 | `è uno` | `è uno` | **unità eliminata** | 1718.327–1718.968 |
| BOA3017 | 1104 | `[uno che m' (ha s]critto prima prima pri]mo anno` | `[uno che m'(ha s]critto xx xxx prima xxx xx prima [xxxxxxxxxx xx pri]mo anno` | `xx xxx xxx xx [xxxxxxxxxx xx` | 1720.564–1725.699 |
| BOA3021 | 585 | `filo` | `[c(io)è i tuoi sembra]no geroglifici filo` | `[c(io)è i tuoi sembra]no geroglifici` | 1235.938–1238.137 |
| TOD1005bis | 146 | `d` | `d s:i parla di molti posti diversi,` | `s:i parla di molti posti diversi,` | 320.77–323.2 |
| KPC003 | 320 | `mi` | `tirò una boccata: (.) in terra madonna mi` | `tirò una boccata: (.) in terra madonna` | 1051.673–1054.493 |
| PBB004 | 132 | `>prima si u~ si<` | `>prima si u~ si<` | **unità eliminata** | 237.255–238.145 |
| PBB004 | 1079 | `che poi` | `che poi` | **unità eliminata** | 2041.443–2041.805 |
| PBB004 | 1081 | `[parlan]do di musica quando eravate giovani capitava di andare a ballare in discoteca?` | `[parlan]do di musica (.) quando eravate giovani vi capitava di andare a ballare in discoteca?` | `(.)` | 2041.961–2046.132 |
| PBB004 | 1140 | `evitare è meglio che::` | `evitare è meglio che::` | **unità eliminata** | 2137.366–2139.037 |
| PBB004 | 1141 | `curare` | `((ride)) curare ((ride))` | `((ride)) ((ride))` | 2139.07–2140.432 |

### 1b. Righe tolte da un commit di lemmatizzazione (19 unità, 21 parole)

Possono essere correzioni volute; la cronologia da sola non lo dimostra.

| Conversazione | Unità | Parole assenti | Testo su `main` | Testo nuovo | Tempi su `main` |
|---|---|---|---|---|---|
| BOA1010 | 298 | `per` | `e avevo messo lo stesso che aveva scelto per lei per spagnolo,` | `e avevo messo lo stesso che aveva scelto lei per spagnolo,` | 628.137–631.288 |
| BOA1014 | 86 | `u)` | `la sposto:: e la metto (uh u) inserirò il suo nome tra e:h quelli che devono fare: l'orale.` | `la sposto:: e la metto (uh) inserirò il suo nome tra e:h quelli che devono fare: l'orale.` | 194.545–202.81 |
| BOA1015 | 176 | `al~]` | `però lo ve~ lo deve valutare poi in base al contesto al[la comunicazione al~]` | `però lo ve~ lo deve valutare poi in base al contesto al[la comunicazione` | 339.29–343.846 |
| BOA3017 | 31 | `cosa` | `quindi col xx (cosa dobbiamo cosa fare)?` | `quindi col xx (cosa dobbiamo fare)?` | 40.227–42.057 |
| BOA3017 | 1167 | `mh` | `mh` | **unità eliminata** | 1815.404–1815.621 |
| BOA3021 | 1007 | `e si` | `e si infi~ ((ride)) e si infila lì in mezzo` | `infi~ ((ride)) e si infila lì in mezzo` | 2112.661–2115.502 |
| BOD2007 | 160 | `il` | `[è il me~] il mezzo preferito poi sì` | `[è il me~] mezzo preferito poi sì` | 377.68–379.626 |
| BOD2007 | 465 | `Á` | `no. (.) più che altro un mio amico guidava un molto forte questo sì (.) Á ma lui è fatto un po' così e::h` | `no. (.) più che altro un mio amico guidava un molto forte questo sì (.) ma lui è fatto un po' così e::h` | 1233.719–1238.13 |
| TOD1005bis | 102 | `è` | `è dappertutto.` | `dappertutto.` | 227.489–228.247 |
| TOD1005bis | 432 | `queste` | `poi se abbiamo proprio fortuna ma non (insomma) non le ho cita:te queste` | `poi se abbiamo proprio fortuna ma non non (insomma) non le ho cita:te` | 1116.205–1119.774 |
| TOD1005bis | 433 | `m:::h` | `e:h=m:::h` | `e:hm` | 1119.861–1121.176 |
| TOD1005bis | 485 | `xxx` | `che celebra il~ i~ il re neo assiro xxx terzo. non so se lo pronuncio bene, ma io non so il neo assiro` | `che celebra il il il re neoassiro salmanassar terzo. non so se lo pronuncio bene, ma io non so il neoassiro` | 1279.299–1286.331 |
| TOD1005bis | 486 | `neo` | `e comunque sono tutti mo:rti quello che quelli che parlavano neo assiro quindi non mi possono contraddire,` | `e comunque sono tutti mo:rti quello che quelli che parlavano assiro quindi non mi possono contraddire,` | 1286.45–1290.68 |
| TOD1005bis | 502 | `a xxx` | `questo monolito è stato mh trovato eh~ eh a (kurk) nel sud della turchia a xxx per questo si chiama monolito di (kurk)` | `questo monolito è stato mh trovato eh eh a kurkh nel sud della turchia per questo si chiama monolito di kurkh` | 1328.118–1333.794 |
| TOD1005bis | 1005 | `il` | `il regno di (xxx) il regno di (xxx)` | `il regno di edom, regno di moab` | 2578.881–2580.951 |
| TOD1005bis | 1135 | `e` | `ci possiamo fermare qui e se abbiamo raggiunto questo punto fondamentale,` | `ci possiamo fermare qui se abbiamo raggiunto questo punto fondamentale,` | 2918.386–2922.856 |
| PBB004 | 143 | `b]eh` | `[beh va b]eh oh (.) punti di vista io non m:h` | `[beh va oh (.) punti di vista io non m:h` | 252.04–254.46 |
| PBB004 | 1045 | `i` | `[xx]x ti piacciono i (.) qu[elli n]uovi` | `[xx]x ti piacciono (.) qu[elli n]uovi` | 1993.046–1995.493 |
| PBC007 | 65 | `da` | `con la città: da da dal dal dal centro` | `con la città: dal dal dal dal centro` | 159.63–162.92 |

Commit che le ha tolte: BOA1010 u298: `eec9f05 2026-11-10 formattazione file`; BOA1014 u86: `517fa2c 2026-04-09 feat: fixed lemmatization inconsistencies`; BOA1015 u176: `eec9f05 2026-11-10 formattazione file`; BOA3017 u31: `eec9f05 2026-11-10 formattazione file`; BOA3017 u1167: `8883707 2026-10-26 update from treebank`; BOA3021 u1007: `27a3a50 2026-11-10 fixed anomalies`; BOD2007 u160: `eec9f05 2026-11-10 formattazione file`; BOD2007 u465: `146a5c7 2026-11-12 fix errors`; TOD1005bis u102: `8883707 2026-10-26 update from treebank`; TOD1005bis u432: `0581b29 2026-10-30 BOA1009 patch and review, wip updates, pipeline guide (work in the review), TODO`; TOD1005bis u433: `8883707 2026-10-26 update from treebank`; TOD1005bis u485: `8883707 2026-10-26 update from treebank`; TOD1005bis u486: `8883707 2026-10-26 update from treebank`; TOD1005bis u502: `eec9f05 2026-11-10 formattazione file`; TOD1005bis u1005: `eec9f05 2026-11-10 formattazione file`; TOD1005bis u1135: `8883707 2026-10-26 update from treebank`; PBB004 u143: `eec9f05 2026-11-10 formattazione file`; PBB004 u1045: `8883707 2026-10-26 update from treebank`; PBC007 u65: `784eb21 2026-11-14 fix errors and uniform columns`.

### 1c. Parole riscritte o unite (10 unità)

Sembrano correzioni (per esempio `se no` → `sennò`).

| Conversazione | Unità | Parole assenti | Testo su `main` | Testo nuovo | Tempi su `main` |
|---|---|---|---|---|---|
| BOA1010 | 245 | `una` | `[ma questa mi] sembra una ragione(voli) nel senso che qui c'è proprio corrispondenza,` | `[ma questa mi] sembrano ragione(voli) nel senso che qui c'è proprio corrispondenza,` | 509.606–513.7 |
| BOA3004 | 525 | `ah ah ah]` | `[ah ah ah ah]` | `((ride))` | 1440.689–1441.969 |
| BOA3004 | 1138 | `è` | `eh ma se le hai fatte al lodo non ha neanche sens~ c'è` | `eh ma se le hai fatte al lodo non ha neanche sens~ >cioè<` | 2863.479–2866.565 |
| BOA3018 | 128 | `em` | `neanche nella maglietta di aitch and em` | `neanche nella maglietta di handm` | 252.576–255.146 |
| BOD1001 | 593 | `re` | `posandole la mano sulle minne ammatula cercava d'ammutarla dal re ((legge))` | `posandole la mano sulle minne ammatula cercava d'ammutarla darrè ((legge))` | 2513.337–2518.265 |
| BOD2005 | 532 | `è` | `[e] mi sa pur io, c'è` | `[e] mi sa pur io, c(io)è` | 1333.54–1334.78 |
| BOD2005 | 534 | `è::` | `però cioè se cioè credo che per la bava di lumaca non ci siano dei trattamenti particolari c'è::` | `però cioè se cioè credo che per la bava di lumaca non ci siano dei trattamenti particolari cioè::` | 1336.116–1341.71 |
| TOA3010 | 433 | `di là` | `comunque al di là dell'esito che avrà questo incontro` | `comunque aldilà dell'esito che avrà questo incontro` | 1353.494–1356.865 |
| TOD1002 | 1407 | `emme` | `<assolutamente evidente perché è quella che ci permette di mandare gli esse emme esse>,` | `<assolutamente evidente perché è quella che ci permette di mandare gli essemmesse` | 4199.673–4205.139 |
| KPC003 | 219 | `no` | `se no scusa eh` | `sennò scusa eh` | 720.384–721.128 |

### 1d. Altre unità eliminate (9)

Il contenuto è un comportamento non verbale, oppure compare nelle unità vicine (unione). I loro tempi si perdono.

| Conversazione | Unità | Testo su `main` | Tempi |
|---|---|---|---|
| BOA1009 | 18 | `[pe:r],` | 51.92–52.366 |
| BOA3017 | 303 | `((ride))` | 463.479–464.389 |
| BOA3017 | 1166 | `[ah]` | 1814.296–1814.646 |
| TOD1002 | 1554 | `ti` | 4691.238–4691.668 |
| TOD1005bis | 228 | `pe:o.` | 530.532–531.111 |
| TOD1005bis | 332 | `~ntonovantadue` | 812.187–813.329 |
| TOD1005bis | 334 | `dieci,` | 816.48–816.91 |
| TOD1005bis | 989 | `°ta::°` | 2527.556–2527.962 |
| PBB004 | 681 | `m::h` | 1288.995–1289.814 |

## 2. Segni da guardare (18 unità)

Dove le parentesi sono in numero diverso da `main`, i numeri sono assegnati in base alla posizione; una sovrapposizione senza corrispondente ha `?`.

| Conversazione | Unità | Problema | Testo nuovo |
|---|---|---|---|
| BOA1003 | 60 | `< >` non bilanciate: `pace` non ricalcolata | `>sì. sì. no io xx mi iscrivo regolarmente e oggi le mando l'email ogg[i stesso] va bene,` |
| BOA1015 | 147 | 2 sovrapposizioni nel testo, 3 numeri su `main` | `a e quindi lei fa una specie di interprete [anche e] prima ovviamente n~ non avv[eniva],` |
| BOA3001 | 743 | 4 sovrapposizioni nel testo, 3 numeri su `main` | `[in bi]blioteca ci son tutti=in biblioteca. in bi[blioteca possiamo beccare] (.) [tu~ tutti]. (.) andrea. (.) matteo [(.)] la marta` |
| BOA3004 | 100 | 0 sovrapposizioni nel testo, 1 numeri su `main` | `in belmeloro otto` |
| BOA3017 | 623 | `[ ]` non bilanciate: `overlaps` non ricalcolata | `[s~ sai che se l'è (mangiat]o)] intero quello grosso gliel'ho portato manzo un [pezzetto me n'ha lasciato]` |
| BOA3017 | 733 | `( )` non bilanciate: `guesses` non ricalcolata; 0 sovrapposizioni nel testo, 1 numeri su `main` | `xx)` |
| BOA3017 | 1104 | `[ ]` non bilanciate: `overlaps` non ricalcolata | `xx xxx xxx xx [xxxxxxxxxx xx` |
| BOA3021 | 978 | `< >` non bilanciate: `pace` non ricalcolata | `c'è (.) ronaldinho quando a un certo punto c'era un arbitro che doveva ammonirlo< si sbagl~ sbaglia cartellino prende il rosso` |
| BOC1001 | 91 | 1 sovrapposizioni nel testo, 0 numeri su `main` | `<evangeliario> [(.)] evangeliario.` |
| BOC1001 | 148 | 1 sovrapposizioni nel testo, 0 numeri su `main` | `avviamento delle tirature e anche del numero dei titoli rispetto [(.)] all'età nonantolana no?` |
| BOC1001 | 150 | 1 sovrapposizioni nel testo, 0 numeri su `main` | `e::hm e quindi xxxxxxx molto presto a, [(.)] a raggiungere dimensioni ragguardevoli no?` |
| BOC1001 | 176 | 1 sovrapposizioni nel testo, 0 numeri su `main` | `xx proprio c'è una norma che prevedeva appunto (.) la la [(.)] compilazione` |
| BOC1005 | 389 | 4 sovrapposizioni nel testo, 1 numeri su `main` | `[avvi]ene poi anche oggi [eh, nel senso che] i laboratori lin[guistici sono] tuttora:: (.) [quindi passi da una di]mensione magari di lavoro più di (.) di gruppo o anche ad una dimensione di (.) possibilità di lavoro più individuale,` |
| BOC1005 | 433 | 1 sovrapposizioni nel testo, 2 numeri su `main` | `[e:]: relativa al suo esame poi lei verbalizzerà:: l'esame.` |
| TOD1005 | 607 | `< >` non bilanciate: `pace` non ricalcolata | `la >popolazione> di malta è` |
| KPC004 | 68 | `< >` non bilanciate: `pace` non ricalcolata | `però< parlando lei >con dei suo(i) ami[ci]<,` |
| KPC004 | 128 | `< >` non bilanciate: `pace` non ricalcolata | `però< con l'idea che lei >in qualche modo poi< torni e vivono >questa cosa insieme<` |
| PBB004 | 1081 | 0 sovrapposizioni nel testo, 1 numeri su `main` | `(.)` |

## 3. Annotazioni di posizione incoerenti

| Conversazione | token_id | Dettaglio |
|---|---|---|
| BOA1001 | 492-7 | `in::,`: prolungamenti non coerenti, già così su `main` |
| BOA1001 | 493-1 | `l::a`: prolungamenti non coerenti, già così su `main` |
| BOA1001 | 606-4 | `(g~)`: prolungamenti non coerenti, già così su `main` |
| BOA1001 | 606-16 | `e:h`: prolungamenti non coerenti, già così su `main` |
| BOA1001 | 606-17 | `[e:]`: prolungamenti non coerenti, già così su `main` |
| BOA1001 | 606-3 | `favaro`: guesses oltre la forma |
| BOA1001 | 606-4 | `(g~)`: overlaps oltre la forma |

## 4. Altro

* Righe del CSV con `span` = `[]` (senza parola): BOD2007 222-17, BOD2007 274-27, BOD2007 394-18, BOD2007 515-24, BOD2007 519-23.
* I recap delle singole conversazioni in `patches/` contengono altre voci `[ ]` (per esempio lemma e UPOS da rivedere).
