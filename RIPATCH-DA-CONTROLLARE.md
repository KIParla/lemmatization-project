# Patch rifatte: cosa resta da controllare

Le patch sono rigenerate da `main`. Le posizioni (`prolongations`, `pace`, `guesses`, `overlaps`) sono calcolate dagli `span` di tutti i token delle unità modificate.
Parentesi e segni di chiusura che il CSV aveva perso sono ripristinati (commit `fix(wip)`).

## 0. Parole ripristinate da `main` (57 token, 24 unità)

Non erano in nessuna versione dei CSV, quindi le patch le cancellavano. Le righe sono copiate da `main`; **lemma e UPOS sono nuovi, assegnati dal contesto senza ascoltare l'audio**. Da ricontrollare i casi con una nota (si correggono nel CSV).

### Annotazioni dubbie (10)

| Conversazione | token_id | `span` | lemma | UPOS | Nota |
|---|---|---|---|---|---|
| BOA1009 | 101-13 | `blu,` | Blu | PROPN | cognome o colore? nel corpus «la professoressa blu» è PROPN |
| BOA3017 | 733-2 | `che]` | che | SCONJ | funzione di «che» non ricostruibile (seguito da parola incomprensibile) |
| BOA3017 | 734-1 | `(cazzo)` | cazzo | INTJ | INTJ o NOUN: dipende da quello che precede (incomprensibile) |
| BOA3017 | 1036-2 | `tpo` | tipo | NOUN | «tpo» come ripetizione di «tipo» |
| BOA3017 | 1102-1 | `uno` | uno | PRON | frase interrotta |
| BOA3017 | 1104-7 | `prima` | prima | ADV | contesto in gran parte incomprensibile |
| BOA3017 | 1104-10 | `prima` | prima | ADV | contesto in gran parte incomprensibile |
| BOA3021 | 585-5 | `filo` | filo | NOUN | parola isolata a fine unità: significato non chiaro |
| TOD1002 | 1554-0 | `ti` | ti | PRON | forse un frammento di parola: in quel caso x/X |
| PBB004 | 1079-0 | `che` | che | SCONJ | «che poi»: unità isolata |

### Le altre

| Conversazione | token_id | `span` | lemma | UPOS |
|---|---|---|---|---|
| BOA1015 | 24-7 | `xx]?` | x | X |
| BOA3017 | 304-0 | `m:h` | mh | INTJ |
| BOA3017 | 554-0 | `oh` | oh | INTJ |
| BOA3017 | 577-2 | `xx]?` | x | X |
| BOA3017 | 684-0 | `xxxxxxx?` | x | X |
| BOA3017 | 712-0 | `m:h` | mh | INTJ |
| BOA3017 | 733-0 | `([eh` | eh | INTJ |
| BOA3017 | 733-1 | `no` | no | ADV |
| BOA3017 | 855-0 | `almeno` | almeno | ADV |
| BOA3017 | 855-1 | `è` | essere | AUX |
| BOA3017 | 855-2 | `gratis` | gratis | ADV |
| BOA3017 | 932-0 | `eh` | eh | INTJ |
| BOA3017 | 982-0 | `mh` | mh | INTJ |
| BOA3017 | 1102-0 | `è` | essere | AUX |
| BOA3017 | 1104-0 | `[uno` | uno | PRON |
| BOA3017 | 1104-1 | `che` | che | PRON |
| BOA3017 | 1104-2 | `m'` | mi | PRON |
| BOA3017 | 1104-3 | `(ha` | avere | AUX |
| BOA3017 | 1104-4 | `s]critto` | scrivere | VERB |
| BOA3017 | 1104-13 | `pri]mo` | primo | ADJ |
| BOA3017 | 1104-14 | `anno` | anno | NOUN |
| TOD1005bis | 146-0 | `d` | x | X |
| KPC003 | 320-7 | `mi` | mi | PRON |
| PBB004 | 132-0 | `>prima` | prima | ADV |
| PBB004 | 132-1 | `si` | si | PRON |
| PBB004 | 132-2 | `u~` | x | X |
| PBB004 | 132-3 | `si<` | si | PRON |
| PBB004 | 1079-1 | `poi` | poi | ADV |
| PBB004 | 1081-0 | `[parlan]do` | parlare | VERB |
| PBB004 | 1081-1 | `di` | di | ADP |
| PBB004 | 1081-2 | `musica` | musica | NOUN |
| PBB004 | 1081-4 | `quando` | quando | SCONJ |
| PBB004 | 1081-5 | `eravate` | essere | AUX |
| PBB004 | 1081-6 | `giovani` | giovane | ADJ |
| PBB004 | 1081-7 | `vi` | vi | PRON |
| PBB004 | 1081-8 | `capitava` | capitare | VERB |
| PBB004 | 1081-9 | `di` | di | ADP |
| PBB004 | 1081-10 | `andare` | andare | VERB |
| PBB004 | 1081-11 | `a` | a | ADP |
| PBB004 | 1081-12 | `ballare` | ballare | VERB |
| PBB004 | 1081-13 | `in` | in | ADP |
| PBB004 | 1081-14 | `discoteca?` | discoteca | NOUN |
| PBB004 | 1140-0 | `evitare` | evitare | VERB |
| PBB004 | 1140-1 | `è` | essere | AUX |
| PBB004 | 1140-2 | `meglio` | meglio | ADV |
| PBB004 | 1140-3 | `che::` | che | SCONJ |
| PBB004 | 1141-1 | `curare` | curare | VERB |

## 1. Altre parole di `main` assenti nel risultato (non ripristinate)

`make_patch.py` considera cancellata ogni parola la cui riga manca nel CSV. L'elenco è ottenuto con un confronto automatico: non garantisce di trovare tutto (per esempio una parola ripetuta può risultare ancora presente).
Il testo precedente è anche su `https://search.corpuskiparla.it/corpus/conversations/<codice>_jefferson.html`.

### 1a. Righe tolte da un commit di lemmatizzazione (19 unità, 21 parole)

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

### 1b. Parole riscritte o unite (10 unità)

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

### 1c. Altre unità eliminate (8)

Alcune sono comportamenti non verbali o sono unite a un'unità vicina (per esempio in TOD1005bis); per parole molto brevi, come `[ah]`, `m::h` o `[pe:r]`, il confronto automatico **non** permette di dire se il contenuto sia rimasto altrove. In tutti i casi si perdono i tempi.

| Conversazione | Unità | Testo su `main` | Tempi |
|---|---|---|---|
| BOA1009 | 18 | `[pe:r],` | 51.92–52.366 |
| BOA3017 | 303 | `((ride))` | 463.479–464.389 |
| BOA3017 | 1166 | `[ah]` | 1814.296–1814.646 |
| TOD1005bis | 228 | `pe:o.` | 530.532–531.111 |
| TOD1005bis | 332 | `~ntonovantadue` | 812.187–813.329 |
| TOD1005bis | 334 | `dieci,` | 816.48–816.91 |
| TOD1005bis | 989 | `°ta::°` | 2527.556–2527.962 |
| PBB004 | 681 | `m::h` | 1288.995–1289.814 |

## 2. Segni da guardare (15 unità)

Dove le parentesi sono in numero diverso da `main`, i numeri sono assegnati in base alla posizione; una sovrapposizione senza corrispondente ha `?`.

| Conversazione | Unità | Problema | Testo nuovo |
|---|---|---|---|
| BOA1003 | 60 | `< >` non bilanciate: `pace` non ricalcolata | `>sì. sì. no io xx mi iscrivo regolarmente e oggi le mando l'email ogg[i stesso] va bene,` |
| BOA1015 | 147 | 2 sovrapposizioni nel testo, 3 numeri su `main` | `a e quindi lei fa una specie di interprete [anche e] prima ovviamente n~ non avv[eniva],` |
| BOA3001 | 743 | 4 sovrapposizioni nel testo, 3 numeri su `main` | `[in bi]blioteca ci son tutti=in biblioteca. in bi[blioteca possiamo beccare] (.) [tu~ tutti]. (.) andrea. (.) matteo [(.)] la marta` |
| BOA3004 | 100 | 0 sovrapposizioni nel testo, 1 numeri su `main` | `in belmeloro otto` |
| BOA3017 | 623 | `[ ]` non bilanciate: `overlaps` non ricalcolata | `[s~ sai che se l'è (mangiat]o)] intero quello grosso gliel'ho portato manzo un [pezzetto me n'ha lasciato]` |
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
