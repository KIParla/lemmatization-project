# Correzioni da fare

Unico file di lavoro, generato il 2026-11-27 dai dati di `wip/` e aggiornato dopo la sistemazione delle righe a/b. Sono **segnalazioni, non errori accertati**; il controllo non è completo e le unità con `code_variation` sono in gran parte escluse. Il file non si aggiorna da solo.

## Come compilare «Correzione»

- `lemma`, oppure `lemma / UPOS` se cambiano entrambi; per cambiare la forma scrivi `forma: …`;
- `OK` per lasciare invariato;
- `proposta` per accettare la proposta, quando indica un valore preciso;
- cella vuota: ancora da guardare. Se correggi a mano in `wip/`, scrivi `a mano`.

Ogni sezione è divisa in gruppi. Quello che scrivi in **«Correzione di gruppo»** vale per tutte le righe del gruppo con la cella vuota; una cella compilata ha la precedenza. Nelle sezioni 1–10 i casi identici sono uniti in una riga (colonna «Occorrenze», conteggio in «N»), con il contesto del primo caso. I «Suggerimento» non sono applicati: valgono solo se li riporti. Le righe già compilate sono in fondo a ogni tabella.

Le sezioni 1–10 riguardano singole righe (ogni riga compare una volta). Nelle sezioni 11 e 12 la correzione vale per **tutte** le occorrenze della coppia; una riga può quindi comparire anche in una sezione precedente.

## Indice

| # | Sezione | Quantità |
|---|---|---|
| 1 | Lemmi con probabile refuso o parola inesistente | 103 righe |
| 2 | Verbi coniugati annotati come nomi o aggettivi | 41 righe |
| 3 | VERB con un lemma che non è un infinito | 70 righe |
| 4 | UPOS probabilmente sbagliato | 77 righe |
| 5 | Punteggiatura rimasta in form o lemma | 13 righe |
| 6 | Forma completata rispetto allo span | 43 righe |
| 7 | Forma e span diversi per altre ragioni | 113 righe |
| 8 | Segnaposto | 49 righe |
| 9 | PROPN con lemma minuscolo | 5 righe |
| 10 | Righe X da decidere | 113 righe |
| 11 | Stessa forma e UPOS, lemmi diversi | 56 coppie |
| 12 | Lemmi maiuscoli non PROPN | 64 coppie lemma+UPOS |
| 13 | Convenzioni e decisioni aperte | |
| 14 | Fuori da `wip/` (moduli) | |

### Gruppi

| Gruppo | Contenuto | Quantità | Senza correzione |
|---|---|---|---|
| 1.1 | Nomi propri | 18 | 0  |
| 1.2 | Numerali | 8 | 0  |
| 1.3 | Refuso presente anche nella forma | 19 | 18 |
| 1.4 | Verbi con infinito sbagliato | 8 | 0  |
| 1.5 | Casi segnati «controllare» | 16 | 15 |
| 1.6 | Nomi, aggettivi e altre parole con lemma o UPOS sbagliato | 34 | 28 |
| 2.1 | Essere, avere, dovere | 7 | 0  |
| 2.2 | Tutti gli altri | 34 | 34 |
| 3.1 | Participi e aggettivi verbali | 20 | 20 |
| 3.2 | Forme verbali: serve solo l’infinito | 10 | 10 |
| 3.3 | Nomi propri | 4 | 0  |
| 3.4 | Nomi di lettere | 3 | 0  |
| 3.5 | Parole inglesi o straniere | 3 | 3 |
| 3.6 | Probabili aggettivi | 12 | 12 |
| 3.7 | Probabili nomi | 11 | 11 |
| 3.8 | Altro | 7 | 7 |
| 4.1 | → INTJ | 6 | 6 |
| 4.2 | → DET (o PRON) | 8 | 8 |
| 4.3 | → VERB o AUX | 18 | 18 |
| 4.4 | → NOUN | 16 | 16 |
| 4.5 | → ADV, ADJ o PRON | 13 | 13 |
| 4.6 | → PROPN | 2 | 2 |
| 4.7 | Casi con condizioni o alternative | 14 | 14 |
| 5.1 | Punteggiatura da togliere | 13 | 13 |
| 6.1 | Forme di «essere» | 15 | 15 |
| 6.2 | Dimostrativi | 6 | 6 |
| 6.3 | Altri verbi | 7 | 7 |
| 6.4 | Altre parole | 15 | 15 |
| 7.1 | Segmenti «x» | 5 | 5 |
| 7.2 | Differisce solo la notazione o l’accento | 9 | 9 |
| 7.3 | Forme ridotte o regionali, con span tra parentesi | 11 | 11 |
| 7.4 | Grafie molto simili: probabile refuso nello span | 55 | 55 |
| 7.5 | Parole diverse, troncate o molto brevi | 33 | 33 |
| 8.1 | Luoghi | 14 | 14 |
| 8.2 | Paesi | 33 | 33 |
| 8.3 | Persone | 2 | 2 |
| 9.1 | Parti di nomi propri | 5 | 5 |
| 10.1 | Già conformi per la lingua (`Language=`) | 10 | 10 |
| 10.2 | Parole o pezzi mascherati con «xx» | 5 | 5 |
| 10.3 | Lettere singole | 25 | 25 |
| 10.4 | Nomi propri, parole straniere e termini tecnici | 21 | 21 |
| 10.5 | Parola intera ripetuta o ripresa | 13 | 13 |
| 10.6 | Parole italiane intere | 13 | 13 |
| 10.7 | Frammenti e monosillabi | 26 | 26 |
| 11.1 | Ambiguità probabilmente legittime | 15 | 15 |
| 11.2 | Infinito contro forma flessa | 17 | 17 |
| 11.3 | Grafie, accenti e nomi propri | 14 | 14 |
| 11.4 | Altro | 10 | 10 |
| 12.1 | Nomi propri → PROPN | 19 | 0 |
| 12.2 | Sigle | 28 | 26 |
| 12.3 | L2 | 2 | 2 |
| 12.4 | Titoli di opere e parole straniere | 15 | 15 |

## 1. Lemmi con probabile refuso o parola inesistente

«controllare»: il lemma non è plausibile ma non so quale sia quello giusto. Se è indicata anche la forma, controlla la trascrizione.

### 1.1 Nomi propri (18 righe)

Suggerimento: lemma con la maiuscola / `PROPN`.

**Correzione di gruppo:** proposta — **applicata a `wip/`**

| Occorrenze (conversazione token_id) | N   | Forma        | Lemma            | UPOS | Motivo o proposta  | Correzione | Contesto (primo caso)                                                         |
| ----------------------------------- | --- | ------------ | ---------------- | ---- | ------------------ | ---------- | ----------------------------------------------------------------------------- |
| BOA3001 1275-8                      | 1   | `eddie`      | `eddia`          | NOUN | Eddie / PROPN      |            | a me per dire piace molto anche [[eddie]] redmayne                            |
| BOA3001 910-5                       | 1   | `firenze`    | `firenza`        | NOUN | Firenze / PROPN    |            | e anche un po' di [[firenze]]                                                 |
| BOA3001 1417-5                      | 1   | `jumanji`    | `jumanjo`        | NOUN | Jumanji / PROPN    |            | anche quello che ha fatto [[jumanji]]                                         |
| BOA3001 1473-9, 1491-3              | 2   | `megan`      | `meganto`        | ADJ  | Megan / PROPN      |            | attrici al mio ragazzo gli piace (.) [[megan]] fox                            |
| BOA3001 1275-9                      | 1   | `redmayne`   | `redmayno`       | ADJ  | Redmayne / PROPN   |            | me per dire piace molto anche eddie [[redmayne]]                              |
| TOA3006 155-24                      | 1   | `rossi`      | `ruotere`        | VERB | Rossi / PROPN      |            | sbagliato io gli ho detto ma eh [[rossi]] mi infatti lui t~ io ti ho          |
| TOA3006 339-13                      | 1   | `stefania`   | `stefanio`       | NOUN | Stefania / PROPN   |            | (.) che ti ho fatto parlare con [[stefania]] e sono stracontenta              |
| PBC007 1255-5                       | 1   | `teresa`     | `tereso`         | ADJ  | Teresa / PROPN     |            | teresa d' austria l' imperatrice [[teresa]] d' austria                        |
| PBC007 1203-1                       | 1   | `treblinka`  | `treblinko`      | ADJ  | Treblinka / PROPN  |            | ma [[treblinka]] è un mucchio di sassi                                        |
| BOA3010 364-1                       | 1   | `veronica`   | `veronico`       | ADJ  | Veronica / PROPN   |            | e [[veronica]] tipo è preoccupata perché sono razzisti                        |
| BOA3001 1394-0                      | 1   | `whoopi`     | `whoopo`         | NOUN | Whoopi / PROPN     |            | [[whoopi]] goldberg (.) anche a me                                            |
| TOA3006 278-22                      | 1   | `america`    | `americo`        | ADJ  | America / PROPN    | proposta   | quest' anno per suicide squad però in [[america]] sono andati certo nel senso |
| TOA3006 333-4                       | 1   | `andrea`     | `andreo`         | ADJ  | Andrea / PROPN     | proposta   | è già qualcosa invece [[andrea]] l' ha vissuto come un eh però                |
| BOA3001 1145-6                      | 1   | `bellatrix`  | `bellatridecimo` | ADJ  | Bellatrix / PROPN  | proposta   | la mamma di charlie (.) è [[bellatrix]] ((ride))                              |
| BOA3001 1458-0                      | 1   | `berlusconi` | `berluscone`     | NOUN | Berlusconi / PROPN | proposta   | [[berlusconi]] (.) mafia                                                      |
| BOA3001 1108-11                     | 1   | `caraibi`    | `caraibo`        | NOUN | Caraibi / PROPN    | proposta   | (.) anche in ehm (.) pirati dei [[caraibi]]                                   |
| BOA3001 1145-3                      | 1   | `charlie`    | `charlia`        | NOUN | Charlie / PROPN    | proposta   | la mamma di [[charlie]] (.) è bellatrix ((ride))                              |

### 1.2 Numerali (8 righe)

Suggerimento: lemma uguale al numero / `NUM`.

**Correzione di gruppo:** lemma = numero / NUM; in `trantasei` anche forma → `trentasei` — **applicata a `wip/`**

| Occorrenze (conversazione token_id) | N   | Forma         | Lemma         | UPOS | Motivo o proposta               | Correzione     | Contesto (primo caso)                                                                    |
| ----------------------------------- | --- | ------------- | ------------- | ---- | ------------------------------- | -------------- | ---------------------------------------------------------------------------------------- |
| PBC007 846-8                        | 1   | `quattordici` | `quattordice` | NOUN | quattordici                     |                | tredici quattor~ noi eravamo ancora bambine tredici [[quattordici]] eravamo bambine però |
| BOA3001 386-5                       | 1   | `trantasei`   | `trantaseo`   | ADJ  | trentasei (anche forma)         |                | grandissimo lui ne aveva tipo [[trantasei]]                                              |
| TOA3006 96-12                       | 1   | `trenta`      | `trento`      | NOUN | trenta / NUM (controllare UPOS) |                | comunque lei lei aveva una quantità di [[trenta]] e lode che era a~ allucinante dici     |
| TOA3006 89-33                       | 1   | `venti`       | `vente`       | ADJ  | venti / NUM                     |                | ventotto boh cioè eh me~ dammi almeno [[venti]] da~ e che dai e dai cioè                 |
| TOA3006 70-14, 102-34               | 2   | `ventisette`  | `ventisetta`  | NOUN | ventisette                      |                | ventisette ed è già come prendere trenta [[ventisette]]                                  |
| BOA3001 825-6; TOA3006 253-17       | 2   | `centodieci`  | `centodiece`  | NOUN | centodieci                      | centodieci/NUM | sì (.) si è laureata con [[centodieci]] e lode                                           |

### 1.3 Refuso presente anche nella forma (19 righe)

Vanno decisi lemma e, se serve, forma (controlla la trascrizione).

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOD2005 314-10 | 1 | `coinqilini` | `coinqilino` | NOUN | coinquilino (anche forma) |  | partire dai commercianti e a finire ai [[coinqilini]] |
| BOD1005 304-4 | 1 | `compelssa` | `compelsso` | ADJ | complesso |  | la costruzione linguistica più [[compelssa]] |
| BOA3015 151-2 | 1 | `convita` | `convire` | VERB | convinto (forma: convinta?) |  | comunque son [[convita]] che ness~ c' è nessun lavoro ti |
| BOA3004 1283-3 | 1 | `convivence` | `$convivence` | NOUN | convivenza |  | come va la [[convivence]] |
| TOD1008 1483-2 | 1 | `destignati` | `destinato` | ADJ | forma: destinati? |  | i manoscritti [[destignati]] alla pubblicazione |
| TOA3008 1933-19 | 1 | `diffiicile` | `diffiicle` | ADJ | difficile |  | esce dallo stesso buco anche se è [[diffiicile]] capire |
| BOA3017 1131-1 | 1 | `erobistiche` | `erobistico` | ADJ | erboristico (anche forma) |  | scienze [[erobistiche]] |
| BOD2007 597-7 | 1 | `frequenìnti` | `frequenìre` | VERB | frequentare (controllare la forma) |  | e ci sono anche dei locali che [[frequenìnti]] o con cui |
| TOA3006 82-10 | 1 | `haii` | `haire` | VERB | avere |  | hai i ventitré di musica eh c' [[haii]] quei votini del cazzo di tecniche delle |
| TOD1005 782-7 | 1 | `liguistica` | `liguistico` | ADJ | linguistico (anche forma) |  | limitato nello spazio cioè u~ una varietà [[liguistica]] circoscritta |
| BOA1001 746-3 | 1 | `lingusitici` | `lingusitico` | ADJ | linguistico (anche forma) |  | perché sui profili [[lingusitici]] secondo me può trovare delle delle informazioni |
| BOA1001 531-12 | 1 | `lingustica` | `lingustico` | ADJ | linguistico (anche forma) |  | che (.) sono fondamentalmente di di educazione [[lingustica]] integrata |
| BOA1001 556-7 | 1 | `materali` | `materale` | NOUN | materiale (anche forma?) |  | ecco lì ci sar~ ci sono diversi [[materali]] nel corso degli anni insomma |
| BOD1011 1662-1 | 1 | `raggazzi` | `raggazzo` | NOUN | ragazzo (anche forma) |  | bene [[raggazzi]] ci vediamo (.) mercoledì |
| TOA1006 261-1 | 1 | `rappresentaizoni` | `rappresentaizone` | NOUN | rappresentazione (anche forma) |  | le [[rappresentaizoni]] popolari |
| TOD1005 765-0 | 1 | `ricodiamoci` | `ricodiamoci` | VERB | ricordare+ci (forma composta) |  | [[ricodiamoci]] questa |
| BOA3021 1570-17 | 1 | `scarpre` | `scarpra` | NOUN | scarpa (anche forma) |  | ((ride)) mi mettevo su strisciando con le [[scarpre]] |
| TOD1005 1443-8 | 1 | `uffiiali` | `uffiiale` | ADJ | ufficiale (anche forma) |  | ha l' arabo fra le sue lingue [[uffiiali]] dove |
| BOA3021 1700-15 | 1 | `baccchette` | `baccchetta` | NOUN | bacchetta (anche forma) | bacchetta | le abbiamo trovate lì c' erano due [[baccchette]] così no |

### 1.4 Verbi con infinito sbagliato (8 righe)

Suggerimento: lemma all’infinito corretto / `VERB`.

**Correzione di gruppo:** infinito corretto / VERB (celle compilate: AUX) — **applicata a `wip/`**

| Occorrenze (conversazione token_id) | N   | Forma         | Lemma           | UPOS | Motivo o proposta   | Correzione | Contesto (primo caso)                                                       |
| ----------------------------------- | --- | ------------- | --------------- | ---- | ------------------- | ---------- | --------------------------------------------------------------------------- |
| BOA1008 66-1                        | 1   | `comunicherò` | `comunicherare` | VERB | comunicare          |            | quindi [[comunicherò]]                                                      |
| BOC1001 147-3                       | 1   | `crebbero`    | `creare`        | VERB | crescere            |            | biblioteche che presto [[crebbero]] siamo in età moderna siamo in epoca     |
| BOD2009 623-2                       | 1   | `interessa`   | `intere`        | NOUN | interessare / VERB  |            | non gli [[interessa]] non ha educazione nei rapporti con le                 |
| BOA3001 1480-10; BOD2018 248-6      | 2   | `piaccia`     | `piacciare`     | VERB | piacere             |            | probabile che una bellissima a me non [[piaccia]] e che una che non piace a |
| BOD2009 462-4                       | 1   | `potevi`      | `poteve`        | ADJ  | potere / AUX o VERB | potere/AUX           | ingegneria informatica infatti cioè [[potevi]] scegliertene una (.) no      |
| PBC007 1071-1                       | 1   | `presento`    | `presentire`    | VERB | presentare          |            | ti [[presento]] neri no non mi ricordo il nome                              |
| BOD2018 287-12                      | 1   | `vorrò`       | `vorere`        | VERB | volere              |   volere/AUX         | mia vita a [TOWN_NAME] e non lo [[vorrò]] mai fare perché                   |

### 1.5 Casi segnati «controllare» (16 righe)

Qui non c’è una proposta: vanno guardati uno per uno.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| PBC007 858-4 | 1 | `apè` | `apere` | VERB | controllare |  | c' erano anche questi [[apè]] |
| TOA3006 136-17, 141-43 | 2 | `isa` | `iso` | ADJ | controllare |  | ha più possibilità di entrare a perché [[isa]] ha un curriculum buo~ cioè ha fatto |
| BOA3001 464-2 | 1 | `lina` | `linare` | VERB | controllare |  | allora aspe~ [[lina]] perdonami però vabbè giusto per farci due |
| BOA3001 1419-2 | 1 | `merto` | `mrire` | VERB | controllare |  | che è [[merto]] l' anno sc~ |
| KPC004 760-2 | 1 | `na` | `nare` | VERB | controllare |  | ((canta)) tu [[na]] nare il cielo inglese |
| BOA3001 613-0 | 1 | `onde` | `ondere` | VERB | controllare |  | [[onde]] evitare problemi (.) che se lei lo |
| BOA3001 1564-10 | 1 | `pe` | `po` | ADJ | controllare |  | un è che uno va a giro [[pe]] i paese senza maglia |
| BOA3001 1643-2 | 1 | `pe` | `pa` | NOUN | controllare |  | qualcuno muore [[pe]] fo~ |
| BOA3001 792-19a | 1 | `pir` | `pire` | VERB | controllare |  | non so di animali fantastici sembravamo due [[pirla]] |
| BOD1003 795-10 | 1 | `quarantadrammi` | `quarantadrammo` | NOUN | controllare divisione |  | a bologna ci son stati più di [[quarantadrammi]] c' è stato il record (.) però |
| BOA3010 523-1, 523-6 | 2 | `re` | `are` | VERB | controllare |  | you' [[re]] both smart cioè you' re both smart |
| PBC007 717-2 | 1 | `recortai` | `recorte` | VERB | controllare |  | della guerra [[recortai]] raccontai dei bombardamenti |
| TOA3006 86-13 | 1 | `totto` | `turre` | VERB | controllare |  | perché io avevo preso (.) ven~ (.) [[totto]] di una parte ventotto (.) e diciotto |
| TOD1005 567-3 | 1 | `certe` | `crire` | VERB | controllare | certo/ADJ | perché ci son [[certe]] parole simili all' italiano |

### 1.6 Nomi, aggettivi e altre parole con lemma o UPOS sbagliato (34 righe)

Suggerimento: seguire la colonna «Motivo o proposta».

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOA3001 1589-1 | 1 | `boni` | `bone` | NOUN | buono |  | mh [[boni]] ((ride)) |
| BOD1005 746-0 | 1 | `enne` | `enere` | VERB | enne / NOUN |  | [[enne]] e o |
| BOA3015 256-2 | 1 | `estate` | `estato` | ADJ | estate / NOUN |  | e quest' [[estate]] ehm quest' estate m~ lui ha conosciuto |
| PBC007 1271-2 | 1 | `fotografi` | `fotografio` | ADJ | fotografo |  | anche pittori [[fotografi]] |
| BOA3001 368-6 | 1 | `gia` | `giare` | VERB | già / ADV |  | intanto ha trentacinque anni (.) che [[gia]] lì |
| TOD1008 1939-0 | 1 | `giustapposte` | `giustapposta` | ADJ | giustapposto |  | [[giustapposte]] |
| KPN014 181-1 | 1 | `liscissimi` | `lisci` | ADJ | liscio |  | sono [[liscissimi]] |
| TOD1005 1378-6 | 1 | `muta` | `mere` | VERB | muto / ADJ |  | e anche se la carta è [[muta]] voi sapete tutti che paesi sono quei |
| BOA3001 224-0 | 1 | `ndo` | `re` | VERB | dove / ADV |  | [[ndo]] sei (.) via |
| BOA3001 926-0 | 1 | `ohi` | `oo` | NOUN | ohi / INTJ |  | [[ohi]] jesus |
| BOA3001 1564-1 | 1 | `ohi` | `oo` | ADJ | ohi / INTJ |  | però [[ohi]] xxxx un è che uno va a |
| PBC007 875-12 | 1 | `poveretto` | `povereggere` | VERB | poveretto / NOUN o ADJ |  | e mi ricordo anche mio padre che [[poveretto]] alla sera |
| TOA3006 221-2 | 1 | `poveretto` | `poverettere` | VERB | poveretto / NOUN o ADJ |  | che io [[poveretto]] lui mi sta sempre a sentire che |
| TOA3006 354-0 | 1 | `presuntuosetti` | `presuntuosettere` | VERB | presuntuosetto / ADJ |  | [[presuntuosetti]] eh eh |
| TOA3006 133-3 | 1 | `queste` | `quedere` | VERB | questo / PRON |  | e quindi sono [[queste]] le cose da fare |
| BOD1011 69-2 | 1 | `ragazzi` | `ragazzare` | VERB | ragazzo / NOUN |  | le valigie [[ragazzi]] mettetele più in qua perché lì proprio |
| BOD2009 410-14 | 1 | `rapporto` | `rapporgere` | VERB | rapporto / NOUN |  | il primo anno abbiamo smesso di averci [[rapporto]] con lui |
| TOA3006 272-15 | 1 | `regà` | `rege` | VERB | ragazzo / NOUN |  | perché gli i giovani se ne vanno [[regà]] io non voglio andarmene |
| BOA3001 1004-3 | 1 | `scalinata` | `scalinare` | NOUN | scalinata |  | c' è una [[scalinata]] |
| BOA3001 382-5 | 1 | `sissima` | `so` | ADJ | sì / INTJ |  | però io ero innamorata per~ [[sissima]] di lui |
| BOA1009 118-7 | 1 | `sordi` | `sorde` | ADJ | sordo |  | ho un amico che ha i genitori [[sordi]] e lui è udente per cui posso |
| BOA1009 152-20 | 1 | `sordi` | `sordare` | VERB | sordo / ADJ o NOUN |  | di lingua dei segni di insegnanti sia [[sordi]] che udenti |
| TOA3008 277-9 | 1 | `stronzissime` | `stronze` | ADJ | stronzo |  | si sono cominciate a fare delle domande [[stronzissime]] |
| BOA3001 1102-2 | 1 | `stupendo` | `stupere` | VERB | stupendo / ADJ |  | cioè è [[stupendo]] xxx |
| TOA3008 1470-3, 1474-0 | 2 | `sui` | `suus` | ADJ | sui (latino: sui generis?) |  | va bene molto [[sui]] generis |
| BOD1005 593-7 | 1 | `vuoto` | `vuore` | VERB | vuoto / ADJ |  | supponiamo che l' insieme delta uno sia [[vuoto]] a noi ci interessa l' aspetto concettuale |
| TOA3010 322-6 | 1 | `wifi` | `wifo` | NOUN | wifi |  | ho difficoltà ogni volta agganciarmi al [[wifi]] del dell' uni |
| BOA3010 571-12 | 1 | `affetto` | `affigente` | VERB | affetto / ADJ | proposta | test per verificare se sei~ se sei [[affetto]] da questa malattia o no |
| BOA3004 1475-15 | 1 | `attrattissime` | `attratte` | ADJ | attratto | proposta | una merda però le masse (.) sono [[attrattissime]] da queste cose qui |
| BOA3001 1314-1 | 1 | `attrici` | `attrico` | ADJ | attore | attrice/NOUN | allora [[attrici]] (.) fammi pensà eh |
| BOA3001 655-1 | 1 | `baci` | `baco` | ADJ | bacio | bacio/NOUN | cuori [[baci]] |
| BOA3001 1499-2 | 1 | `begli` | `beglio` | NOUN | bello | bello/ADJ | ha dei [[begli]] occhi ma |
| BOA3017 756-8 | 1 | `calze` | `calzo` | NOUN | calza | OK | tutti vola tutti per aria con le [[calze]] tutte colorate |

## 2. Verbi coniugati annotati come nomi o aggettivi

### 2.1 Essere, avere, dovere (7 righe)

Da scegliere `VERB` o `AUX`.

**Correzione di gruppo:** secondo le singole celle — **applicata a `wip/`**

| Occorrenze (conversazione token_id) | N   | Forma   | Lemma    | UPOS | Motivo o proposta   | Correzione  | Contesto (primo caso)                                             |
| ----------------------------------- | --- | ------- | -------- | ---- | ------------------- | ----------- | ----------------------------------------------------------------- |
| TOA3006 364-4                       | 1   | `avevi` | `avere`  | NOUN | avere / VERB        | avere / AUX | ah ma me l' [[avevi]] anche già detto solo che mi                 |
| KPC001 247-8                        | 1   | `devi`  | `deve`   | ADJ  | dovere / VERB o AUX | dovere / AUX | è meglio perché se arrivi prestissimo poi [[devi]] aspetta le una |
| TOA3006 75-0                        | 1   | `devi`  | `devo`   | NOUN | dovere / VERB o AUX | dovere / AUX            | [[devi]] per forz~ forza prendere                                 |
| BOA3004 716-6                       | 1   | `eri`   | `ero`    | ADJ  | essere / AUX o VERB | essere/VERB            | e l' anno scorso tu dov' [[eri]]                                  |
| BOD2005 459-1                       | 1   | `eri`   | `essere` | NOUN | essere / VERB       | essere/VERB             | ah [[eri]] tu non l' avevo visto                                  |
| KPN014 122-4                        | 1   | `hai`   | `avere`  | NOUN | avere / VERB        | avere/VERB             | ve ma (.) l' [[hai]]                                              |
| KPN014 126-0                        | 1   | `saran` | `essere` | NOUN | essere / VERB       |   essere/AUX          | [[saran]] rimasti contenti                                        |

### 2.2 Tutti gli altri (34 righe)

Suggerimento: `proposta` per tutto il gruppo (infinito / `VERB`).

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| TOD1016 340-4 | 1 | `andar` | `andare` | NOUN | andare / VERB |  | ma specialmente con l' [[andar]] del tempo |
| KPC003 578-1 | 1 | `butto` | `buttare` | NOUN | buttare / VERB |  | mi [[butto]] |
| TOA3006 99-0 | 1 | `capisci` | `capisce` | NOUN | capire / VERB |  | [[capisci]] non eh no |
| BOD2009 589-6 | 1 | `capivi` | `capivo` | NOUN | capire / VERB |  | già quando ci eravamo presentati lo [[capivi]] che il classico cagacazzo cioè nel senso |
| PTA002 12-2 | 1 | `conosci` | `conosce` | NOUN | conoscere / VERB |  | che lingue [[conosci]] |
| BOA3001 666-1 | 1 | `dissi` | `disso` | NOUN | dire / VERB |  | glielo [[dissi]] guarda |
| KPC003 166-2 | 1 | `dormo` | `dormire` | NOUN | dormire / VERB |  | così non [[dormo]] |
| BOD1005 1022-3 | 1 | `esiste` | `esista` | NOUN | esistere / VERB |  | dall' ultimo dall' [[esiste]] zeta che è conseguente dell' implicazione benissimo |
| TOA3010 5-6 | 1 | `fatta` | `fare` | NOUN | fare / VERB |  | no che ne esiste proprio una [[fatta]] così |
| BOD1005 830-5 | 1 | `guardate` | `guardare` | NOUN | guardare / VERB |  | ecco io sto semplicemente dicendo [[guardate]] che c' è un utilizzo significativo di |
| BOA1010 333-0 | 1 | `immagino` | `immaginare` | NOUN | immaginare / VERB |  | [[immagino]] sì (.) sì sì |
| TOD1005 122-17 | 1 | `inizierei` | `iniziereo` | NOUN | iniziare / VERB |  | della lezione però alle due e dieci [[inizierei]] |
| TOA1006 39-1 | 1 | `inserisco` | `inserire` | NOUN | inserire / VERB |  | la [[inserisco]] un~ una piccola parte proprio una (.) |
| BOA3017 1165-11 | 1 | `interrompo` | `interrompere` | NOUN | interrompere / VERB |  | si sta per scaricare il telefono quindi [[interrompo]] qua |
| TOA3006 162-7 | 1 | `mandi` | `mando` | NOUN | mandare / VERB |  | che tu (.) vai (.) cioè gli [[mandi]] la sceneggiatura o il cortometraggio |
| KPC003 95-1 | 1 | `mangi` | `mangiare` | NOUN | mangiare / VERB |  | la [[mangi]] lì per pran~ |
| KPC003 226-15 | 1 | `mangi` | `mangio` | NOUN | mangiare / VERB |  | mangi troppo svieni se non man~ se [[mangi]] poco svieni (.) ma ammazzati scusa eh |
| PBC007 892-13 | 1 | `occupata` | `occupare` | NOUN | occupare / VERB |  | occupata prima dai tedeschi e poi dopo [[occupata]] |
| BOA3001 520-3 | 1 | `odieresti` | `odieresto` | NOUN | odiare / VERB |  | saresti cioè la [[odieresti]] lei o così (.) sì |
| TOA3006 150-12 | 1 | `pensa` | `penso` | ADJ | pensare / VERB |  | cuore lei proprio cioè lei dice cose [[pensa]] che bello se io te e lucio |
| BOA3021 1890-2 | 1 | `pensi` | `penso` | ADJ | pensare / VERB |  | tanto dove [[pensi]] che eh dove pensate che and~ che |
| TOA3006 323-36 | 1 | `piantati` | `piantare` | NOUN | piantare / VERB |  | non farlo bisogno vuol dire stare fermi [[piantati]] a terra |
| BOD1011 80-0 | 1 | `presumo` | `presumere` | NOUN | presumere / VERB |  | [[presumo]] che si possa alzare il volume da |
| BOA3001 1683-6 | 1 | `rimani` | `rimano` | ADJ | rimanere / VERB |  | quella del signore degli anelli cioè [[rimani]] io io ogni volta sono così davanti |
| BOA3001 1703-12 | 1 | `rimani` | `rimano` | NOUN | rimanere / VERB |  | cedric ti prego non andare a twilight [[rimani]] con noi |
| TOD1005 499-2 | 1 | `rispondete` | `rispondeto` | ADJ | rispondere / VERB |  | classe (.) [[rispondete]] |
| BOA3012 137-2 | 1 | `riuscissi` | `riuscire` | NOUN | riuscire / VERB |  | ma guarda [[riuscissi]] a dormire un po' di più io |
| BOA3001 336-17 | 1 | `rompi` | `rompo` | NOUN | rompere / VERB |  | (.) dici scocci da noi vuol dire [[rompi]] (.) sì |
| TOD1002 1779-0 | 1 | `scusi` | `scusare` | NOUN | scusare / VERB |  | [[scusi]] professore |
| TOA3008 62-1 | 1 | `somiglia` | `somiglio` | NOUN | somigliare / VERB |  | le [[somiglia]] tantissimo hai visto come fa |
| BOA1001 620-12 | 1 | `trova` | `trovo` | NOUN | trovare / VERB |  | riflessione è stata già fatta e la [[trova]] |
| BOC1001 95-1 | 1 | `troviamo` | `trovare` | NOUN | trovare / VERB |  | vi [[troviamo]] all' interno (.) eh numerose miniature cioè |
| PBC007 1246-3 | 1 | `visiti` | `visito` | NOUN | visitare / VERB |  | che tu lo [[visiti]] andando a praga |
| TOD1005 148-2 | 1 | `volete` | `volere` | NOUN | volere / VERB |  | se le [[volete]] |

## 3. VERB con un lemma che non è un infinito

Spesso participi: va scelto l’infinito, oppure l’UPOS è ADJ o NOUN.

### 3.1 Participi e aggettivi verbali (20 righe)

Hanno una proposta di infinito. Per ciascuno: infinito / `VERB`, oppure `ADJ` con lemma participio.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOA3004 1536-0 | 1 | `accusato` | `accusato` | VERB | accusare |  | [[accusato]] |
| BOA1015 138-7 | 1 | `agguerrita` | `agguerrito` | VERB | agguerrire |  | esatto e lei poi è molto più [[agguerrita]] quindi per ogni cosa subito alza la |
| TOA3008 449-11 | 1 | `agitato` | `agitato` | VERB | agitare |  | mi sono accorto dopo perché ero proprio [[agitato]] no |
| TOC1006 75-25 | 1 | `animato` | `animato` | VERB | animare |  | che ha vita nel (.) che è [[animato]] dallo spirito del popolo e così via |
| PBC007 1013-4 | 1 | `attraversato` | `attraversato` | VERB | attraversare |  | dopo sono arrivati hanno [[attraversato]] il fiume il ponte era stato |
| BOA1025 31-0 | 1 | `basato` | `basato` | VERB | basare |  | [[basato]] sull' età genere (.) e |
| BOA3013 305-1 | 1 | `comparsa` | `comparsa` | VERB | comparire |  | è [[comparsa]] |
| BOA3013 134-5 | 1 | `complicato` | `complicato` | VERB | complicare |  | poi eh è un po' [[complicato]] da spiegare |
| BOA1008 60-3 | 1 | `comunicato` | `comunicato` | VERB | comunicare |  | io ho già [[comunicato]] che |
| TOA3010 455-9; TOD1005 964-3 | 2 | `concentrato` | `concentrato` | VERB | concentrare |  | cosa in più magari sei da solo [[concentrato]] |
| BOA3001 992-9; BOD2018 48-7, 49-3 | 3 | `preferita` | `preferito` | VERB | preferire |  | un sacco (.) sai la mia scena [[preferita]] qual è |
| BOA3001 1448-3, 1465-3 | 2 | `preferito` | `preferito` | VERB | preferire |  | è il film [[preferito]] dal mio ragazzo non so perché gli |
| TOA3010 361-7 | 1 | `ricorrente` | `ricorrente` | VERB | ricorrere |  | però un sogno che facevo a volte [[ricorrente]] era io che guidavo |
| BOA3021 1022-28 | 1 | `spinto` | `spinto` | VERB | spingere |  | lo tocca come a dire mi ha [[spinto]] lui x tipo |
| TOD1002 1765-5 | 1 | `stampato` | `stampato` | VERB | stampare |  | è più vecchio del testo [[stampato]] in bastoncini |
| BOD1001 323-4 | 1 | `stato` | `stato` | VERB | essere, stare |  | di certo c' era [[stato]] errori ((legge)) |

### 3.2 Forme verbali: serve solo l’infinito (10 righe)

Suggerimento: infinito indicato / `VERB`; controlla i casi in cui la parola è un nome (`progetti`, `subito`, `posto`).

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOD2018 66-19 | 1 | `abiti` | `abito` | VERB | abitare |  | o resti più nella zona dove dove [[abiti]] |
| BOA1006 197-0 | 1 | `cancello` | `cancello` | VERB | cancellare |  | [[cancello]] licia xxx e metto il suo nome |
| BOA1006 114-5 | 1 | `documento` | `documento` | VERB | documentare |  | quindi sì pos~ mh mi [[documento]] e |
| TOD1002 1609-0 | 1 | `espliciti` | `esplicito` | VERB | esplicitare |  | [[espliciti]] |
| BOA1025 74-11 | 1 | `mostro` | `mostro` | VERB | mostrare |  | se trovo (.) esempi va bene lo [[mostro]] ma penso che in quello |
| TOD1005bis 144-1 | 1 | `posto` | `posto` | VERB | porre, postare |  | allora [[posto]] che un sacco di dialetti non hanno |
| BOA1006 128-5 | 1 | `progetti` | `progetto` | VERB | progettare |  | della se ci sono stati [[progetti]] presso le scuole a partire da questa |
| TOD1005bis 325-1a | 1 | `raccontar` | `raccontar` | VERB | raccontare |  | per [[raccontarvela]] |
| BOD2018 176-3a | 1 | `ritagliar` | `ritagliar` | VERB | ritagliare |  | e se volevo [[ritagliarmi]] anche dei momenti miei non facevo difficoltà |
| TOD1016 530-10 | 1 | `subito` | `subito` | VERB | subire |  | saputo che la sua bella era aveva [[subito]] un affronto sarebbe partito per lavare |

### 3.3 Nomi propri (4 righe)

Suggerimento: `PROPN`.

**Correzione di gruppo:** PROPN — **applicata a `wip/`**

| Occorrenze (conversazione token_id) | N   | Forma      | Lemma      | UPOS | Motivo o proposta        | Correzione | Contesto (primo caso)                                        |
| ----------------------------------- | --- | ---------- | ---------- | ---- | ------------------------ | ---------- | ------------------------------------------------------------ |
| BOA3016 60-1                        | 1   | `ale`      | `Ale`      | VERB | controllare lemma e UPOS |            | cioè [[ale]] è da mo che mi raccontava che                   |
| BOD2005 366-17                      | 1   | `ballarò`  | `Ballarò`  | VERB | controllare lemma e UPOS |            | attrazione difatti sono tantissimi i turisti nel [[ballarò]] |
| TOD1008 254-1                       | 1   | `beatrice` | `Beatrice` | VERB | controllare lemma e UPOS |            | quando [[beatrice]] lo incontra alla fine del purgatorio     |
| BOA3004 1160-0                      | 1   | `stefania` | `Stefania` | VERB | controllare lemma e UPOS |            | [[stefania]]                                                 |

### 3.4 Nomi di lettere (3 righe)

Suggerimento: `NOUN`.

**Correzione di gruppo:** NOUN — **applicata a `wip/`**

| Occorrenze (conversazione token_id) | N   | Forma  | Lemma  | UPOS | Motivo o proposta        | Correzione | Contesto (primo caso)                   |
| ----------------------------------- | --- | ------ | ------ | ---- | ------------------------ | ---------- | --------------------------------------- |
| BOD1005 836-7                       | 1   | `bi`   | `bi`   | VERB | controllare lemma e UPOS |            | esiste un ics tale che a implica [[bi]] |
| BOD1003 268-1                       | 1   | `effe` | `effe` | VERB | controllare lemma e UPOS |            | non [[effe]]                            |
| BOD1005 357-0                       | 1   | `zeta` | `zeta` | VERB | controllare lemma e UPOS |            | [[zeta]] bi                             |

### 3.5 Parole inglesi o straniere (3 righe)

Da decidere secondo le linee guida sul code-switching.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOA3018 632-1 | 1 | `coming` | `coming` | VERB | controllare lemma e UPOS |  | fare [[coming]] out quindi dire la propria vera |
| BOA3021 1089-5 | 1 | `imagine` | `imagine` | VERB | controllare lemma e UPOS |  | e gli hanno fatto cantare [[imagine]] (.) di john lennon |
| BOA3010 1100-0 | 1 | `win` | `win` | VERB | controllare lemma e UPOS |  | [[win]] |

### 3.6 Probabili aggettivi (12 righe)

Suggerimento: `ADJ`, lemma al maschile singolare.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOA3010 1088-1 | 1 | `bastardi` | `bastardo` | VERB | controllare lemma e UPOS |  | che [[bastardi]] |
| BOD1004 475-12 | 1 | `distrofica` | `distrofico` | VERB | controllare lemma e UPOS |  | la microglia invecchia e diventa senescente e [[distrofica]] la microglia non sarebbe più in grado |
| TOA3008 1863-15, 1864-3 | 2 | `fortunato` | `fortunato` | VERB | controllare lemma e UPOS |  | deve cioè ogni giorno eh se sei [[fortunato]] insomma |
| KPN014 119-2 | 1 | `grosse` | `grosso` | VERB | controllare lemma e UPOS |  | sì sono [[grosse]] tipo così o un po' meno |
| TOD1002 602-1, 629-3 | 2 | `illimitato` | `illimitato` | VERB | controllare lemma e UPOS |  | quasi [[illimitato]] come il pubblico della televisione |
| TOD1005bis 980-1 | 1 | `incerta` | `incerto` | VERB | controllare lemma e UPOS |  | è [[incerta]] |
| BOD1003 223-3 | 1 | `infinite` | `infinito` | VERB | controllare lemma e UPOS |  | immagino che siano [[infinite]] tesserine vediam se la matematica mi aiuta |
| TOD1008 694-9 | 1 | `letterati` | `letterato` | VERB | controllare lemma e UPOS |  | saprà compiere una lettura ponderata dei testi [[letterati]] eccetera |
| TOA1006 452-5 | 1 | `ospedaliere` | `ospedaliero` | VERB | controllare lemma e UPOS |  | delle malattie quelle indigene quelle [[ospedaliere]] me lo dice lei e io le |
| TOD1016 985-7 | 1 | `ottava` | `ottavo` | VERB | controllare lemma e UPOS |  | sulla sesta ma poi ancora settima e [[ottava]] |

### 3.7 Probabili nomi (11 righe)

Suggerimento: `NOUN`, lemma al singolare.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOA3021 1736-3 | 1 | `caldo` | `caldo` | VERB | controllare lemma e UPOS |  | dio po' che [[caldo]] |
| BOA1015 290-5 | 1 | `computer` | `computer` | VERB | controllare lemma e UPOS |  | ce li ho già nel [[computer]] sì sì |
| PBC007 645-2 | 1 | `passare,` | `passare,` | VERB | controllare lemma e UPOS |  | un lasciapassare [[passare,]] un nullaosta osta di |
| BOA3001 1108-9 | 1 | `pirati` | `pirato` | VERB | controllare lemma e UPOS |  | cosa io (.) anche in ehm (.) [[pirati]] dei caraibi |
| BOA3004 1416-2 | 1 | `prostituti` | `prostituto` | VERB | controllare lemma e UPOS |  | sui bambini [[prostituti]] però (.) che è un argomento che |
| BOA1001 575-4 | 1 | `quesiti` | `quesito` | VERB | controllare lemma e UPOS |  | soprattutto tenendo conto che [[quesiti]] vanno assemblati per aree |
| BOD1011 1390-4 | 1 | `ragazzi` | `ragazzo` | VERB | controllare lemma e UPOS |  | è questa la differenza [[ragazzi]] |
| TOD1002 1766-1 | 1 | `sciocchezze` | `sciocchezze` | VERB | controllare lemma e UPOS |  | sono [[sciocchezze]] il punto è |
| TOA3010 335-1 | 1 | `vacca` | `vacca` | VERB | controllare lemma e UPOS |  | porca [[vacca]] |
| BOA3004 52-1; KPN014 264-2 | 2 | `vino` | `vino` | VERB | controllare lemma e UPOS |  | che [[vino]] |

### 3.8 Altro (7 righe)

Da guardare uno per uno.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| KPN014 524-1 | 1 | `abba` | `abbastanza` | VERB | controllare lemma e UPOS |  | eh [[abba]] |
| TOD1002 873-1 | 1 | `che` | `che` | VERB | controllare lemma e UPOS |  | capite [[che]] razza che razza di attrezzature ha questa |
| TOD1005 323-0 | 1 | `egiziano` | `egiziano` | VERB | controllare lemma e UPOS |  | [[egiziano]] |
| BOA3018 369-4 | 1 | `già` | `già` | VERB | controllare lemma e UPOS |  | vabbè ma io avevo [[già]] pensato a tutto non ti preoccupare |
| BOA3015 115-7 | 1 | `molte` | `molto` | VERB | controllare lemma e UPOS |  | ma è stata molto utile perché avrei [[molte]] critiche da da fare |
| BOD1003 467-3 | 1 | `perché` | `perché` | VERB | controllare lemma e UPOS |  | si ferma semplicemente [[perché]] siamo arrivati a zero quattro nove nove |
| KPN014 306-6 | 1 | `tanto` | `tanto` | VERB | controllare lemma e UPOS |  | io in più con lui è [[tanto]] che non lo vedo non c' è |

## 4. UPOS probabilmente sbagliato

### 4.1 → INTJ (6 righe)

Suggerimento: `INTJ`.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOD2009 215-3; TOA3008 181-2 | 2 | `beh` | `beh` | ADJ | INTJ |  | l' avete compra~ [[beh]] ci sta anche noi abbiamo fatto così |
| KPC004 161-7; TOA3006 101-10 | 2 | `boh` | `boh` | ADJ | INTJ |  | beh ci sta come film d' amore [[boh]] (.) non vedo niente di di x |
| TOA3006 187-7, 293-2 | 2 | `boh` | `boh` | ADV | INTJ |  | e poi sono anche cose che dici [[boh]] cioè io pago settemila ottomila euro per |

### 4.2 → DET (o PRON) (8 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOC1005 418-7 | 1 | `altri` | `altri` | CCONJ | DET o PRON |  | perché sono perché sono a~ allego anche [[altri]] materiali e quindi sì è sempre bene |
| PBC007 383-3, 521-6 | 2 | `quel` | `quello` | ADJ | DET |  | da da da [[quel]] periodo al periodo medievale |
| BOA1017 6-1; PBC007 671-1 | 2 | `quella` | `quello` | ADJ | DET |  | ah [[quella]] mail |
| BOA1010 64-5; PBC007 519-1 | 2 | `quelle` | `quello` | ADJ | DET |  | mh cioè è solo per [[quelle]] discipline lì |
| BOA1017 18-8 | 1 | `quest'` | `questo` | ADJ | DET |  | se vanno bene tutti gli esami di [[quest']] anno giugno luglio |

### 4.3 → VERB o AUX (18 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOA3017 1056-2 | 1 | `era` | `essere` | INTJ | AUX o VERB |  | no (.) [[era]] |
| PBC007 1264-3 | 1 | `era` | `era` | ADV | AUX o VERB |  | quindi c' è [[era]] come un villaggio |
| BOA3015 289-1 | 1 | `faccio` | `faccio` | NOUN | VERB |  | gli [[faccio]] oddio ma è di è di fronte |
| BOD2009 218-8; TOA3006 300-14 | 2 | `guarda` | `guarda` | NOUN | VERB |  | che cosa vogliam farne io ho detto [[guarda]] |
| TOD1005 264-8 | 1 | `guarda` | `guardo` | ADJ | VERB o INTJ |  | ti prende per mano e ti dice [[guarda]] |
| BOC1008 137-12 | 1 | `ho` | `ho` | ADJ | AUX o VERB |  | per esempio essevio oppure nei costrutti presentativi [[ho]] ics che c' è ics che |
| BOA3013 122-11; TOA3006 176-14 | 2 | `penso` | `penso` | NOUN | VERB |  | è il nostro o quello di agrigento [[penso]] sia il nostro |
| BOA3021 1303-6 | 1 | `puoi` | `puo` | DET | AUX |  | poi (.) è anche vero che [[puoi]] s~ cioè (.) in realtà cioè nel |
| PBB004 243-3; TOA3006 224-53 | 2 | `sai` | `sai` | ADV | VERB |  | non lo so [[sai]] i giovani io coi giovani non ho |
| BOA3017 691-0 | 1 | `so` | `sapere` | ADV | VERB |  | [[so]] che la proclamazione è alle due fino |
| BOA3010 397-14 | 1 | `sono` | `essere` | CCONJ | AUX o VERB |  | questi sono razzisti da fare schifo però [[sono]] anche gentili io non capisco |
| TOA3006 293-38 | 1 | `vado` | `vado` | NOUN | VERB |  | tornare cioè io non vorrei mai dire [[vado]] e non torno più |
| TOA3006 287-27 | 1 | `vai` | `vai` | ADV | VERB |  | tanto rispetto ad altri posti perché minchia [[vai]] una settimana mi spenno tutto quello che |
| BOA3021 730-2 | 1 | `voglio` | `voglio` | NOUN | VERB o AUX |  | eh dai [[voglio]] dire gli devi |
| BOA3010 836-8 | 1 | `volevo` | `volevo` | NOUN | VERB o AUX |  | mi piaceva il caffè e siccome lo [[volevo]] |

### 4.4 → NOUN (16 righe)

Suggerimento: `NOUN`.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOA3010 375-4 | 1 | `amore` | `amore` | ADJ | NOUN |  | eh cioè gli danno [[amore]] li coccolano eccetera eccetera però comunque sei |
| BOC1005 237-8 | 1 | `base` | `base` | ADP | NOUN |  | ehm l' insegnamento (.) mh varia in [[base]] (.) all' età |
| BOC1005 260-2 | 1 | `base` | `base` | ADV | NOUN |  | ehm in [[base]] a questa diciamo che l' insegnante può |
| TOD1002 264-0 | 1 | `base` | `base` | ADJ | NOUN |  | [[base]] della comunicazione umana |
| BOD1005 317-5 | 1 | `esempio` | `esempio` | ADJ | NOUN |  | i~ aggiungere altri operatori ad [[esempio]] operatore iota |
| TOA3008 1644-21 | 1 | `genere` | `genere` | VERB | NOUN |  | su facebook la dice lunga su che [[genere]] (.) cioè non per (.) bistrattare facebook |
| TOA3008 1493-2 | 1 | `libro` | `libro` | ADP | NOUN |  | come oggetto [[libro]] (.) i due che ho visto da |
| PTA002 12-1, 14-1 | 2 | `lingue` | `lingue` | NUM | NOUN |  | che [[lingue]] conosci |
| BOD2009 133-5 | 1 | `mamma` | `mamma` | ADJ | NOUN |  | mia anche mia mamma mia [[mamma]] luce e televisione |
| BOD1011 818-14 | 1 | `matrimonio` | `matrimonio` | ADJ | NOUN |  | di vista giuridico tra matrimonio combinato e [[matrimonio]] forzato perché quello forzato uno dei due |
| BOA3004 1328-13 | 1 | `mondo` | `mondo` | ADJ | NOUN |  | pagina e venti minuti di radio tre [[mondo]] |
| BOD2009 87-2; TOA3006 69-2 | 2 | `musica` | `musica` | ADJ | NOUN |  | ma almeno [[musica]] bella |
| TOA3006 64-8 | 1 | `musica` | `musicare` | VERB | NOUN |  | vero però come faccio cioè allora io [[musica]] eh per prendere eh più a parte |
| BOD1011 1003-3 | 1 | `punto` | `punto` | PRON | NOUN |  | prima di tutto [[punto]] di vista emico |

### 4.5 → ADV, ADJ o PRON (13 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| KPN014 628-5 | 1 | `appunto` | `appuntare` | VERB | ADV |  | eh no quello grosso (.) [[appunto]] ti stavo dicendo che era mio |
| PBC007 546-3 | 1 | `appunto` | `appunto` | ADJ | ADV |  | era un paese [[appunto]] di Romagna meldola forlì |
| BOA3004 727-1 | 1 | `bello` | `bello` | PRON | ADJ |  | che [[bello]] non dover più partire per pisa |
| BOA3021 962-7 | 1 | `comunque` | `comunque` | DET | ADV |  | se arrivi in serie ci guarda che [[comunque]] tipo gli anni che fai se rimani |
| BOA3017 1060-0, 1148-1 | 2 | `cos'` | `cosa` | ADV | PRON |  | [[cos']] è che ha detto scusa |
| BOD2009 163-14 | 1 | `magari` | `magari` | ADJ | ADV |  | la prima vol~ cioè le altre volte [[magari]] dormivo via però |
| BOA3004 1446-3 | 1 | `non` | `non` | NOUN | ADV |  | non vede altro [[non]] è che xx |
| BOA3018 230-0 | 1 | `non` | `non` | INTJ | ADV |  | [[non]] so se ci fosse prima non sono |
| TOD1016 986-0 | 1 | `perché` | `perché` | ADJ | SCONJ o ADV |  | [[perché]] in realtà |
| BOD1011 679-3 | 1 | `più` | `più` | ADP | ADV |  | chi può produrre [[più]] informazioni più più dati |
| BOD1003 938-0 | 1 | `primo` | `primo` | ADP | ADJ o ADV |  | [[primo]] perché non muore nessuno (.) secondo perché |
| BOA3004 1719-2 | 1 | `tu` | `tu` | ADP | PRON |  | è vero [[tu]] il kebab spesso lo lasci |

### 4.6 → PROPN (2 righe)

Suggerimento: `PROPN`.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| TOD1008 456-1, 1039-0 | 2 | `petrarca` | `Petrarca` | ADV | PROPN |  | eh [[petrarca]] aveva ricevuto la laurea |

### 4.7 Casi con condizioni o alternative (14 righe)

Da guardare uno per uno.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOD1005 288-4 | 1 | `ad` | `ad` | NOUN | ADP |  | ed è l' unico [[ad]] essere re di francia |
| BOD1005 903-1, 910-1 | 2 | `che` | `che` | NOUN | SCONJ o PRON |  | tale [[che]] |
| BOC1005 134-4 | 1 | `cosa` | `cosa` | DET | PRON o DET interrogativo: controllare |  | questa oggettività da che [[cosa]] può essere invece (.) rinforzata |
| BOD2009 474-4; TOD1005bis 52-3 | 2 | `e` | `e` | NOUN | CCONJ, salvo il nome della lettera |  | eh non niente dai [[e]] lui |
| TOA3008 1401-1 | 1 | `la` | `là` | ADV | forma là? |  | mettiamoci [[la]] perché qua è siamo troppo vicini al |
| BOA3017 937-17 | 1 | `ne` | `in` | ADP | PRON o in+il: controllare |  | tutto compreso il dildo che c' aveva [[ne]] il ((ride)) |
| KPC003 180-9, 180-11 | 2 | `ne` | `ne` | CCONJ | CCONJ con lemma né |  | è un capello corto non può essere [[ne]] mio ne tuo (.) perché dovrebbe essere |
| PBB004 707-3 | 1 | `o` | `o` | INTJ | CCONJ |  | perché son chiusi [[o]] son chiusi i manicomi |
| BOA1005 75-15 | 1 | `punto` | `puntare` | VERB | NOUN, salvo il verbo puntare |  | è un' enorme biblioteca quindi io lì [[punto]] a raccogliere tantissimo materiale |
| BOA3021 1533-15 | 1 | `tipo` | `tipo` | SCONJ | NOUN o ADV |  | (.) perché di solito la gente legge [[tipo]] le prime tre quattro lettere x |
| TOA3006 79-9 | 1 | `tipo` | `tipo` | DET | NOUN o ADV |  | poi mi dà fastidio perché io ho [[tipo]] tipo sei sette trenta di cui tipo |

## 5. Punteggiatura rimasta in form o lemma

### 5.1 Punteggiatura da togliere (13 righe)

Suggerimento: togliere la punteggiatura in tutto il gruppo.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOD2005 589-1 | 1 | `arancioni,,` | `arancione` | ADJ | togliere la punteggiatura |  | sono [[arancioni,,]] |
| TOA3008 1281-0 | 1 | `bourdieu..` | `Bourdieu` | PROPN | togliere la punteggiatura |  | [[bourdieu..]] |
| BOD2005 642-0 | 1 | `capi?'` | `capire` | VERB | togliere la punteggiatura |  | [[capi?']] |
| BOD1011 1448-2 | 1 | `culturali,` | `culturale` | ADJ | togliere la punteggiatura |  | sono pratiche [[culturali,]] di determinati popoli |
| BOD2007 489-7 | 1 | `era::` | `essere` | AUX | togliere la punteggiatura |  | cioè siamo arrivati lì che la spiaggia [[era::]] cioè non c' era ancora troppa gente |
| BOD2005 282-15 | 1 | `faccia,,` | `faccia` | NOUN | togliere la punteggiatura |  | senza manco senza manco il sorriso in [[faccia,,]] |
| BOD2005 99-0 | 1 | `mado':` | `Madonna` | PROPN | togliere la punteggiatura |  | [[mado':]] per me era bellissimo |
| KPC001 536-12 | 1 | `mado'::` | `Madonna` | PROPN | togliere la punteggiatura |  | l' ha passato okay (.) ma venerdì [[mado'::]] |
| TOA3008 1998-0 | 1 | `papà.,` | `papà` | NOUN | togliere la punteggiatura |  | [[papà.,]] |
| TOD1002 811-18 | 1 | `ro:ck,,` | `rock` | NOUN | togliere la punteggiatura |  | è un professore che parla di di [[ro:ck,,]] |
| TOA3008 1315-1 | 1 | `saint-exupéry.` | `Saint-Exupéry` | PROPN | togliere la punteggiatura |  | de [[saint-exupéry.]] |
| TOA3008 1313-1 | 1 | `saint~exupéry.` | `Saint-Exupéry` | PROPN | togliere la punteggiatura |  | de [[saint~exupéry.]] |
| TOD1005 1299-2 | 1 | `un.,` | `uno` | DET | togliere la punteggiatura |  | facciamo (.) [[un.,]] |

## 6. Forma completata rispetto allo span

La convenzione è che `form` conserva la forma pronunciata. Alcuni casi possono essere refusi dello span, da lasciare.

### 6.1 Forme di «essere» (15 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| PBC007 575-6 | 1 | `erano` | `essere` | AUX | forma: eran |  | da da da fasciste sempre vestite [[erano]] tutte figlie di |
| BOD2007 490-3; BOD2009 5-1, 12-9, 55-4 | 4 | `siamo` | `essere` | AUX | forma: siam |  | la mattina ci [[siamo]] messi subito lì e la spiaggia era |
| BOD2007 404-13, 422-1, 441-13, 499-1, 526-1, 533-6, 540-0; BOD2009 58-0, 568-3 | 9 | `sono` | `essere` | AUX | forma: son |  | sono l' unico maschio tutte le altre [[sono]] donne però l' unico maschio x ((ride)) |
| PBC007 9-1 | 1 | `sono` | `essere` | VERB | forma: son |  | benissimo [[sono]] cinquant' anni che abi~ sessant' anni |

### 6.2 Dimostrativi (6 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| TOD1016 570-3 | 1 | `quest'` | `questo` | DET | forma: ques' |  | ha solo (.) [[quest']] aria qua |
| TOD1005bis 988-1 | 1 | `questa` | `questo` | PRON | forma: ques |  | di [[questa]] |
| KPC004 724-28 | 1 | `queste` | `questo` | DET | forma: ste |  | so se hai presente che ci stanno [[queste]] stradine |
| BOD2007 519-8 | 1 | `questi` | `questo` | PRON | forma: sti |  | mi manc~ dopo se riesco a dare [[questi]] due qua a settembre dopo me ne |
| KPC004 618-3 | 1 | `questi` | `questo` | DET | forma: sti |  | vediamo se troviamo [[questi]] due libri |
| KPC004 678-6 | 1 | `questo` | `questo` | DET | forma: sto |  | di solito no però voleva solo [[questo]] costume intero |

### 6.3 Altri verbi (7 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOD2007 400-4, 418-9, 500-13 | 3 | `abbiamo` | `avere` | AUX | forma: abbiam |  | in estate sì infatti [[abbiamo]] fatto l' ultima cena lì (.) per |
| PBB004 765-5 | 1 | `hai` | `avere` | AUX | forma: ha |  | però tu bologn~ tu gina [[hai]] detto subito sì |
| TOD1005bis 795-16 | 1 | `parlate` | `parlare` | VERB | forma: parlat |  | delle poche lingue semitiche che vengono ancora [[parlate]] (.) in numeri consistenti comunque |
| BOD2007 310-10 | 1 | `stanno` | `stare` | AUX | forma: stan |  | comunque è la periferia adesso insomma (.) [[stanno]] nascendo delle case in periferia che son |
| PBB004 890-8 | 1 | `teleno~` | `teleno~` | VERB | forma: teleno |  | molto queste queste cose qui poi le [[teleno~]] le telenovelas |

### 6.4 Altre parole (15 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOA3017 902-0 | 1 | `a~` | `x` | X | forma: a |  | [[a~]] doppia parentesi testa di cazzo ((ride)) |
| PBC007 432-2 | 1 | `cosa` | `cosa` | PRON | forma: cos' |  | e quindi [[cosa]] era nell' ottocento questo quartiere cosa è |
| TOD1016 589-10 | 1 | `dell'` | `di+il` | ADP+DET | forma: dell |  | è questa idea del non avere tempo [[dell']] dell' andar di fretta |
| BOA3017 668-0 | 1 | `eh` | `eh` | INTJ | forma: e |  | [[eh]] sì |
| BOA3017 1057-2 | 1 | `la` | `la` | PRON | forma: l |  | una cagata [[la]] deve spara' sempre e comunque xxx |
| BOD2009 245-7 | 1 | `la` | `la` | PRON | forma: l' |  | e quindi adesso (.) per una settimana [[la]] accendevan di notte |
| BOA3017 487-1 | 1 | `mhmh` | `mhmh` | INTJ | forma: mh |  | [[mhmh]] |
| TOD1016 1128-3 | 1 | `poi` | `poi` | ADV | forma: po |  | mo ((canta)) e [[poi]] so~ |
| TOD1016 467-5 | 1 | `scelta` | `scelta` | NOUN | forma: scelt |  | qualità del verso per la [[scelta]] delle rime delle parole eccetera |
| BOD2009 30-20 | 1 | `sessanta` | `sessanta` | NUM | forma: sessant' |  | euro per fare la festa dei suoi [[sessanta]] anni |
| PBC007 683-0 | 1 | `siccome` | `siccome` | ADV | forma: siccom |  | [[siccome]] il mio è un vecchio convento |
| BOA3017 892-10 | 1 | `ti` | `ti` | NOUN | forma: t |  | mi mi vuoi chiamare troia con la [[ti]] maiuscola non lo posso censurare |
| BOD2009 200-10 | 1 | `trentuno` | `trentuno` | NUM | forma: trentun' |  | sappia~ ah ciò quello grande c' ha [[trentuno]] anni |
| TOD1005bis 722-2 | 1 | `una` | `uno` | DET | forma: un |  | ci sono [[una]] serie di parole è una delle radici |
| PBB004 143-1 | 1 | `vabbè` | `vabbè` | INTJ | forma: va |  | beh [[vabbè]] oh (.) punti di vista io non |

## 7. Forma e span diversi per altre ragioni

Molti sono refusi della trascrizione corretti in `form` (`OK`). Controlla quelli in cui le due parole sono diverse: possono essere errori di allineamento.

### 7.1 Segmenti «x» (5 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOA3017 766-6 | 1 | `co~` | `x` | X | span: (c[osa) |  | celiaci eh ma oh eh oh [[co~]] fai |
| BOA3017 798-3 | 1 | `c~` | `x` | X | span: ci)] |  | ah direi che [[c~]] ce stamo pure a trattene' troppo secondo |
| BOD2009 189-4 | 1 | `x` | `x` | X | span: ca[xx] |  | ho portato via la [[x]] |
| TOD1016 26-4 | 1 | `x` | `x` | X | span: xxxxare |  | sì mi ha detto [[x]] mh mh mh |
| TOD1016 27-5 | 1 | `x` | `x` | X | span: xxxxxare |  | sì sì però è vero [[x]] |

### 7.2 Differisce solo la notazione o l’accento (9 righe)

Stesse lettere, a parte segni e accenti. Suggerimento: `OK`.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOD2007 22-0 | 1 | `sì` | `sì` | ADV | span: [si:: |  | [[sì]] mh diciamo intorno agli ottanta metri quadrati |
| BOD2018 37-0, 149-0 | 2 | `sì` | `sì` | ADV | span: si. |  | [[sì]] cioè diciamo che io ho sempre vissuto |
| BOD2018 75-20, 138-18 | 2 | `sì` | `sì` | ADV | span: si |  | la bici o cioè andare a piedi [[sì]] ma durante il giorno è possibile perché |
| BOD2018 179-0, 229-0 | 2 | `sì` | `sì` | ADV | span: [si]. |  | [[sì]] |
| BOD2018 274-0 | 1 | `sì` | `sì` | ADV | span: [si] |  | [[sì]] |
| BOD2018 358-0 | 1 | `sì` | `sì` | ADV | span: [si:] |  | [[sì]] |

### 7.3 Forme ridotte o regionali, con span tra parentesi (11 righe)

Controlla quale delle due grafie va in `form`.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOA3017 798-4 | 1 | `ce` | `ci` | PRON | span: (ci) |  | ah direi che c~ [[ce]] stamo pure a trattene' troppo secondo me |
| BOA3017 647-10, 759-7 | 2 | `de` | `di` | ADP | span: (di) |  | cosa più bella del mondo l' ovo [[de]] pasqua |
| BOA3017 773-2 | 1 | `esse` | `essere` | AUX | span: (e]ssere) |  | cioè deve [[esse]] un' intolleranza |
| BOA3017 774-5 | 1 | `esse` | `essere` | AUX | span: (essere) |  | abbastanz~ cioè la percentuale deve [[esse]] alta |
| BOA3017 977-7 | 1 | `magni` | `mangiare` | VERB | span: (mang[i::]) |  | tanto ti fa pure schifo perché lo [[magni]] |
| BOA3017 647-9 | 1 | `ovo` | `uovo` | NOUN | span: (uovo) |  | la cosa più bella del mondo l' [[ovo]] de pasqua |
| BOA3017 798-5 | 1 | `stamo` | `stare` | VERB | span: (stiamo) |  | ah direi che c~ ce [[stamo]] pure a trattene' troppo secondo me |
| BOA3017 852-10, 939-10 | 2 | `te` | `te` | PRON | span: (ti) |  | con 'sti capelli pari matto quindi non [[te]] guardo |
| BOA3017 483-3 | 1 | `tornamo` | `tornare` | VERB | span: (torniamo) |  | la finiremo quando [[tornamo]] xxxxxx |

### 7.4 Grafie molto simili: probabile refuso nello span (55 righe)

Selezione automatica per somiglianza. Suggerimento: `OK`, dopo una scorsa (possono esserci differenze di flessione, per esempio `andati` / `andata`).

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| TOD1016 1293-3 | 1 | `accompagnamento` | `accompagnamento` | NOUN | span: accompagnamente |  | viene espresso dall' [[accompagnamento]] e lui invece canta |
| TOD1005bis 436-7 | 1 | `albicocche` | `albicocca` | NOUN | span: albibocche |  | sì dillo ta~ al massimo se dici [[albicocche]] dico no albicocche no |
| TOD1016 757-1 | 1 | `alcun` | `alcuno` | DET | span: alun |  | senza [[alcun]] ordine d~ la danza sia ((legge)) |
| TOD1016 1324-15 | 1 | `altra` | `altro` | ADJ | span: alra |  | quinto ma non può andare fino dall' [[altra]] parte |
| TOD1016 571-17 | 1 | `altri` | `altro` | ADJ | span: altir |  | di (.) voi qua vadano e gli [[altri]] vadan là ma |
| TOD1005bis 1146-11 | 1 | `andati` | `andare` | VERB | span: andata |  | più sassi su cui scrivere e sono [[andati]] al sud |
| TOD1016 748-15 | 1 | `andati` | `andare` | VERB | span: andarti |  | quella cerca menar e fin qua siamo [[andati]] di seguito ((legge)) |
| TOD1005bis 831-4 | 1 | `archeologi` | `archeologo` | NOUN | span: archeologici |  | e per comodità gli [[archeologi]] hanno detto vabbé t~ tutto quello che |
| TOD1016 1000-8 | 1 | `arriviamo` | `arrivare` | VERB | span: arrivaimo |  | sua pace la mia dipende vedete che [[arriviamo]] a dieci |
| BOA3017 687-1 | 1 | `assai` | `assai` | ADV | span: sai |  | ma [[assai]] stiamo a casa per cena |
| TOD1005bis 336-3 | 1 | `calendario` | `calendario` | NOUN | span: caledario |  | dopo cristo nel [[calendario]] |
| KPC003 422-6 | 1 | `chicchi` | `chicco` | NOUN | span: chicci |  | mi si sono staccati tutti i [[chicchi]] (.) dell' uva |
| TOD1016 1411-10 | 1 | `chiederò` | `chiedere` | VERB | span: chioederò |  | non sono programma d' esame non vi [[chiederò]] mai né il totale cromatico né un' |
| PBB004 678-2 | 1 | `cinquant'` | `cinquanta` | NOUN | span: cinquantanni |  | dopo i [[cinquant']] anni non è più possibile farlo |
| PBB004 741-6 | 1 | `cinquant'` | `cinquanta` | NUM | span: cinquantanni |  | no no basta (.) dopo i [[cinquant']] anni bisogna stare a casa |
| KPN014 376-5 | 1 | `circa` | `circa` | NOUN | span: circia |  | con ottanta fino a uno [[circa]] |
| TOD1016 780-5 | 1 | `completare` | `completare` | VERB | span: ocompletare |  | che mi danno modo di [[completare]] la melodia |
| BOD2018 23-13 | 1 | `delle` | `del` | DET | span: dalle |  | io non lo so ma ho visto [[delle]] foto |
| TOD1016 761-14 | 1 | `devi` | `dovere` | AUX | span: d:vi |  | decina devi aumentar devi aumentar devi aumentar [[devi]] (.) devi aumentar ((legge)) |
| TOD1016 1380-2 | 1 | `dodici` | `dodici` | NUM | span: didici |  | usa questi [[dodici]] suoni (.) alla pari (.) tutti insieme |
| TOD1016 1027-5 | 1 | `esempio` | `esempio` | NOUN | span: esemio |  | questa qua è proprio l' [[esempio]] di un' aria |
| TOD1016 1353-13 | 1 | `fate` | `fare` | VERB | span: fare |  | le scale cromatiche sono quelle dove voi [[fate]] tutti |
| BOD2007 17-3 | 1 | `grande` | `grande` | ADJ | span: grande::[o:] |  | è una casa [[grande]] |
| TOD1016 1402-5 | 1 | `imbrogliato` | `imbrogliare` | VERB | span: imbroglaito |  | mh non so se ho [[imbrogliato]] ancora di più le carte o mi |
| TOD1016 1050-5 | 1 | `instabile` | `instabile` | ADJ | span: istabile |  | quindi di una melodia continuamente [[instabile]] (.) eh |
| TOD1016 1232-0 | 1 | `intellettuale` | `intellettuale` | ADJ | span: intelletutale |  | [[intellettuale]] |
| TOD1016 1029-8 | 1 | `invece` | `invece` | ADV | span: inveche |  | subito dunque don ottavio è una voce [[invece]] più chiara |
| TOD1005bis 1012-2 | 1 | `lingua` | `lingua` | NOUN | span: ingua |  | in questa [[lingua]] safaitica che alcuni dicono non tutti ma |
| BOA3017 623-13 | 1 | `manco` | `manco` | ADV | span: manzo |  | mangiato intero quello grosso gliel' ho portato [[manco]] un pezzetto me n' ha lasciato |
| TOD1005bis 233-7 | 1 | `metodo` | `metodo` | NOUN | span: meotodo |  | si applica quello che si chiama il [[metodo]] comparativo |
| TOD1016 418-7 | 1 | `millesettecentottantasei` | `millesettecentottantasei` | NUM | span: millesettecentottantEsei |  | la prima le nozze di figaro (.) [[millesettecentottantasei]] |
| TOD1005bis 516-11 | 1 | `napoletano` | `napoletano` | ADJ | span: napolentano |  | su un muro ah matteo è un [[napoletano]] |
| TOD1005bis 518-8 | 1 | `napoletano` | `napoletano` | ADJ | span: napolentano. |  | dicono ah qua c' era matteo il [[napoletano]] e invece no |
| TOD1005bis 936-0 | 1 | `negev` | `Negev` | PROPN | span: neghev |  | [[negev]] is~ deserto israeliano e nord dell' arabia |
| TOD1005bis 662-0 | 1 | `okay` | `ok` | INTJ | span: oaky, |  | [[okay]] |
| BOA3017 1042-2 | 1 | `parla` | `parlare` | VERB | span: parlan |  | è vero [[parla]] così |
| BOA3017 652-8 | 1 | `perfetto` | `perfetto` | ADJ | span: perfettp |  | bene siamo pari a p~ a posto [[perfetto]] |
| TOD1016 1369-5 | 1 | `pianoforte` | `pianoforte` | NOUN | span: panofo::rte |  | quando l' accordatore prova il [[pianoforte]] o voi vi volete scaldare le dita |
| TOD1016 908-12 | 1 | `psicologia` | `psicologia` | NOUN | span: psicologie |  | a un caso particolare proprio legato alla [[psicologia]] di questo |
| BOD2018 81-9 | 1 | `quaranta` | `quaranta` | NUM | span: quaranti |  | ne sono pochi e passano tipo ogni [[quaranta]] minuti ogni mezz' ora così quindi in |
| TOD1005bis 680-1 | 1 | `ricchi` | `ricco` | ADJ | span: ricchì |  | così [[ricchi]] benestanti quando i romani arrivano |
| TOD1005bis 11-3 | 1 | `richiederebbe` | `richiedere` | VERB | span: richierebbe |  | ovviamente questo non [[richiederebbe]] un lavoro (.) infinito |
| BOD2009 288-16 | 1 | `risentono` | `risentire` | VERB | span: risentono°[é |  | se ne fregano non è che si [[risentono]] come se non dicessi nien~ |
| TOD1005bis 945-8 | 1 | `safaitico` | `safaitico` | NOUN | span: <safaritico>, |  | è una lingua che hanno chiamato safa~ [[safaitico]] |
| TOD1016 901-13 | 1 | `scivolamento` | `scivolamento` | NOUN | span: scivolamente |  | ma vi voglio solo far sentire quello [[scivolamento]] sono pochi secondi |
| TOD1016 426-4 | 1 | `scriverà` | `scrivere` | VERB | span: scirverà |  | e un' altra ne [[scriverà]] dopo |
| TOD1005bis 333-2 | 1 | `seicentodieci` | `seicentodieci` | NUM | span: seicento, |  | prima sura [[seicentodieci]] |
| TOD1005bis 1110-2 | 1 | `sembra` | `sembrare` | VERB | span: semra |  | che abbiamo [[sembra]] che parlassero una lingua |
| TOD1016 656-10 | 1 | `sempre` | `sempre` | ADV | span: smepre |  | naturalmente voce di basso quindi c' è [[sempre]] quella |
| TOD1016 1251-3 | 1 | `sempre` | `sempre` | ADV | span: semrpe.° |  | lo lo ripeto [[sempre]] |
| TOD1016 719-4 | 1 | `simultaneamente` | `simultaneamente` | ADV | span: simultaneamenrte |  | e le fa suonare [[simultaneamente]] proprio come si usava |
| BOD1005 942-1 | 1 | `sostituire` | `sostituire` | VERB | span: sostituite |  | semplicemente [[sostituire]] |
| TOD1016 727-2 | 1 | `sovrapposizione` | `sovrapposizione` | NOUN | span: spvrapposizione |  | quella tipica [[sovrapposizione]] anche acustica che mozart |
| TOD1016 657-9 | 1 | `stravolgevo` | `stravolgere` | VERB | span: stavolgevo |  | connotazione che io adesso vi s~ vi [[stravolgevo]] lie~ lievemente ma comunque rimane identico alla |
| TOD1005bis 571-15 | 1 | `tempo` | `tempo` | NOUN | span: tempoa |  | stiamo parlando sempre di un sacco di [[tempo]] fa |

### 7.5 Parole diverse, troncate o molto brevi (33 righe)

**Da controllare uno per uno:** possibili errori di allineamento.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| PBB004 248-0 | 1 | `a` | `a` | INTJ | span: al |  | [[a]] mh |
| PBB004 285-8 | 1 | `ai` | `a+il` | ADP+DET | span: i |  | vi ricordate che vi è accaduta legata [[ai]] portici |
| TOA3010 433-1 | 1 | `al` | `aldilà` | ADV | span: aldilà |  | comunque [[al]] dell' esito che avrà questo incontro |
| TOD1005bis 294-2 | 1 | `amorreo` | `amorreo` | NOUN | span: =amo |  | con l' [[amorreo]] che è un' altra lingua semitica estinta |
| BOA3017 642-3 | 1 | `ci` | `ci` | PRON | span: ti |  | non è che [[ci]] tengo più di tanto |
| BOD2018 194-12 | 1 | `de` | `di` | ADP | span: da |  | però era proprio l' esigenza de sta [[de]] sola in dei momenti |
| TOD1005bis 797-7 | 1 | `discendente` | `discendente` | NOUN | span: discen |  | nel nel suo alfabeto che è un [[discendente]] antico discendente discendente di di di questo |
| PBB004 848-3 | 1 | `e` | `e` | CCONJ | span: è:]: |  | perché eri piccoli~ [[e]] in famiglia no |
| PBB004 528-3 | 1 | `eh` | `eh` | INTJ | span: °vabbè°] |  | sì sì sì [[eh]] eh ((borbotta)) |
| TOD1005bis 364-0 | 1 | `eh` | `eh` | INTJ | span: he |  | [[eh]] queste tre fasi in |
| BOC1001 36-0 | 1 | `ehm` | `ehm` | INTJ | span: e::hm::e |  | [[ehm]] così po~ poté riprendere la sua attività |
| TOD1005bis 762-0 | 1 | `glielo` | `gli+lo` | PRON+PRON | span: li |  | [[glielo]] compravano i copti tutti gli compravano st' |
| PBB004 1086-1 | 1 | `i` | `il` | DET | span: di |  | finiti [[i]] giochi perché lei no in discoteca non |
| TOD1005bis 227-0 | 1 | `indoeuropeo` | `indoeuropeo` | NOUN | span: <i::ndo |  | [[indoeuropeo]] |
| TOD1005bis 240-8 | 1 | `indoeuropeo` | `indoeuropeo` | NOUN | span: indo |  | indietro indietro indietro proviamo a ricostruire questo [[indoeuropeo]] quindi la domanda è |
| BOA3021 296-12 | 1 | `intrasmissione` | `intrasmissione` | NOUN | span: trasmissione |  | gente la gente che chiamava benson in [[intrasmissione]] per dire |
| BOA3017 620-0 | 1 | `io` | `io` | PRON | span: [perché |  | [[io]] ti ho detto che |
| TOD1005bis 994-12 | 1 | `iscrizione` | `iscrizione` | NOUN | span: iscri |  | slide di questa però c' è un' [[iscrizione]] che è stata trovata a wadi sirhan |
| TOD1005bis 829-3 | 1 | `iscrizioni` | `iscrizione` | NOUN | span: iscri |  | alcune di queste [[iscrizioni]] |
| BOA3017 1077-8 | 1 | `lia` | `Lia` | PROPN | span: (lei) |  | quando lui piglia per il culo a [[lia]] e la fa incazzare è uguale |
| TOD1005bis 832-7 | 1 | `lo` | `il` | DET | span: le |  | di di quelli che sono oggi sono [[lo]] yemen e l' oman lo chiamiamo nordarabico |
| PBB004 988-12 | 1 | `mi` | `mi` | PRON | span: ho |  | son scappato via non ho fatto non [[mi]] han visto neanche |
| TOD1005bis 1141-0 | 1 | `nel` | `in+il` | ADP+DET | span: sel |  | [[nel]] setti~ sesto settimo secolo questi li troviamo |
| BOC1005 389-16 | 1 | `passare` | `passare` | VERB | span: passi |  | i laboratori linguistici sono tuttora (.) quindi [[passare]] da una dimensione magari di lavoro più |
| TOD1005bis 985-6 | 1 | `più` | `più` | ADV | span: pù |  | ma ce n' é una molto [[più]] vecchia che è stata trovata |
| PBC007 432-11 | 1 | `poi` | `poi` | ADV | span: pai |  | nell' ottocento questo quartiere cosa è diventato [[poi]] |
| BOA3017 691-3, 694-7 | 2 | `proclamazione` | `proclamazione` | NOUN | span: programmazione |  | so che la [[proclamazione]] è alle due fino alle cinque sei |
| TOD1005bis 722-3 | 1 | `serie` | `serie` | NOUN | span: sarei |  | ci sono una [[serie]] di parole è una delle radici per |
| TOD1016 877-7 | 1 | `si` | `si` | PRON | span: di |  | e don giovanni è uno che quando [[si]] mette in testa un' idea non molla |
| BOA3017 620-1 | 1 | `ti` | `ti` | PRON | span: xxx] |  | io [[ti]] ho detto che |
| PBB004 722-0 | 1 | `vabbè` | `vabbè` | INTJ | span: beh |  | eh [[vabbè]] ma i privati non sono lì per |
| TOD1005bis 906-5 | 1 | `è` | `essere` | AUX | span: e, |  | la storia della lingua araba [[è]] |

## 8. Segnaposto

Comprende le forme `@nome…` e `[TOWN_NAME]` / `[PLACE_NAME]` / `[PERSON_NAME]`.

### 8.1 Luoghi (14 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOA3004 1188-0 | 1 | `@nome_luogo` | `[PLACENAME]` | X | segnaposto: lemma PLACE_NAME (luoghi), TOWN_NAME (paesi) o quello che scegli per le persone |  | [[@nome_luogo]] |
| BOD2007 155-18, 349-2, 385-2 | 3 | `@nomeluogo` | `x` | X | segnaposto: lemma PLACE_NAME (luoghi), TOWN_NAME (paesi) o quello che scegli per le persone |  | essendo dall' altra parte della città perché [[@nomeluogo]] è dalla parte opposta |
| BOD2009 58-2 | 1 | `@nomeluogo` | `@nomeluogo` | NOUN | segnaposto: lemma PLACE_NAME (luoghi), TOWN_NAME (paesi) o quello che scegli per le persone |  | sono di [[@nomeluogo]] come tutta la mia famiglia |
| TOA3010 369-0, 370-0, 372-0 | 3 | `@nomeluogo` | `@nomeluogo` | X | segnaposto: lemma PLACE_NAME (luoghi), TOWN_NAME (paesi) o quello che scegli per le persone |  | [[@nomeluogo]] |
| BOA3017 572-5, 573-1; BOD2018 112-7, 134-5, 134-8, 154-6 | 6 | `[PLACE_NAME]` | `@nomeluogo` | PROPN | segnaposto: lemma PLACE_NAME (luoghi), TOWN_NAME (paesi) o quello che scegli per le persone |  | che sarebbe la tedesca di [[[PLACE_NAME]]] |

### 8.2 Paesi (33 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOA3001 907-4 | 1 | `@nomepaese` | `@nomepaese` | ADJ | segnaposto: lemma PLACE_NAME (luoghi), TOWN_NAME (paesi) o quello che scegli per le persone |  | abbiamo infamato (.) mezza [[@nomepaese]] e mezza bologna ((ride)) |
| BOA3015 176-4 | 1 | `@nomepaese` | `@nomepaese` | NOUN | segnaposto: lemma PLACE_NAME (luoghi), TOWN_NAME (paesi) o quello che scegli per le persone |  | nel senso (.) a [[@nomepaese]] o in ticino perché (.) non mi |
| BOD2007 138-3, 237-18, 327-5, 328-3 | 4 | `@nomepaese` | `x` | X | segnaposto: lemma PLACE_NAME (luoghi), TOWN_NAME (paesi) o quello che scegli per le persone |  | ehm diciamo che [[@nomepaese]] è una città (.) eh insomma (.) |
| BOD2007 11-6, 274-16 | 2 | `@nomepaese,` | `x` | X | segnaposto: lemma PLACE_NAME (luoghi), TOWN_NAME (paesi) o quello che scegli per le persone |  | okay (.) allora (.) abito a [[@nomepaese,]] |
| BOD2007 381-7 | 1 | `@nomepaese,` | `NOME_PAESE` | PROPN | segnaposto: lemma PLACE_NAME (luoghi), TOWN_NAME (paesi) o quello che scegli per le persone |  | sì si no sono anche loro a [[@nomepaese,]] |
| BOD2007 142-6 | 1 | `@nomepaese?` | `x` | X | segnaposto: lemma PLACE_NAME (luoghi), TOWN_NAME (paesi) o quello che scegli per le persone |  | e tu come come ti muovi per [[@nomepaese?]] |
| BOD2007 380-12 | 1 | `@nomepaese?,` | `NOME_PAESE` | PROPN | segnaposto: lemma PLACE_NAME (luoghi), TOWN_NAME (paesi) o quello che scegli per le persone |  | trovare ogni tanto sono anche loro a [[@nomepaese?,]] |
| BOD2018 20-3, 25-4, 68-8, 98-2, 261-9, 261-15, 281-24, 284-7, 287-8, 289-17, 292-6, 293-7, 293-10, 297-1, 314-7, 322-15, 349-15, 355-11, 357-9, 361-4, 365-23, 372-2 | 22 | `[TOWN_NAME]` | `@nomepaese` | PROPN | segnaposto: lemma PLACE_NAME (luoghi), TOWN_NAME (paesi) o quello che scegli per le persone |  | io abito a [[[TOWN_NAME]]] e a piedi una decina di minuti |

### 8.3 Persone (2 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOA3017 579-1, 585-11 | 2 | `[PERSON_NAME]` | `@nomepersona` | PROPN | segnaposto: lemma PLACE_NAME (luoghi), TOWN_NAME (paesi) o quello che scegli per le persone |  | davvero [[[PERSON_NAME]]] si chiama |

## 9. PROPN con lemma minuscolo

Sembrano parti di nomi propri.

### 9.1 Parti di nomi propri (5 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| TOD1005bis 451-6 | 1 | `al-kitāb` | `al-Kitāb` | PROPN | PROPN con lemma minuscolo |  | quello che si chiama solo [[al-kitāb]] |
| BOA1017 149-3; KPC008 674-1, 677-2 | 3 | `de` | `de` | PROPN | PROPN con lemma minuscolo |  | classici cuore di [[de]] amicis eccetera |
| BOD1011 1574-3 | 1 | `the` | `the` | PROPN | PROPN con lemma minuscolo |  | c' era save [[the]] children |

## 10. Righe X da decidere

Lettere, frammenti, lapsus, parole di altre lingue non classificate. Le righe che nella colonna «Motivo o proposta» hanno `Language=` sono già conformi per la lingua.

### 10.1 Già conformi per la lingua (`Language=`) (10 righe)

Suggerimento: `OK`.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| TOD1005bis 500-0 | 1 | `arbâi` | `arbâi` | X | Language=ara |  | [[arbâi]] non si sa bene l~ la traduzione |
| TOD1005bis 579-1, 584-0 | 2 | `bakr` | `bakr` | X | Language=ara |  | e [[bakr]] |
| KPC008 114-17 | 1 | `kau` | `kau` | X | Language=que |  | anche un che si traduce anche sumak [[kau]] kausay i~ in quechua |
| KPC008 114-18 | 1 | `kausay` | `kausay` | X | Language=que |  | un che si traduce anche sumak kau [[kausay]] i~ in quechua |
| TOD1005bis 578-0, 582-0 | 2 | `nāqat` | `nāqat` | X | Language=ara |  | [[nāqat]] |
| KPC008 114-16 | 1 | `sumak` | `sumak` | X | Language=que |  | è anche un che si traduce anche [[sumak]] kau kausay i~ in quechua |
| TOD1005bis 114-3 | 1 | `yurid` | `yurid` | X | Language=ara |  | del verbo 'aarada [[yurid]] |
| TOD1005bis 995-3 | 1 | `ḥā` | `ḥā` | X | Language=ara |  | credo (.) con [[ḥā]] |

### 10.2 Parole o pezzi mascherati con «xx» (5 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOD1005 774-4 | 1 | `axx` | `axx` | X | X con lemma diverso da x |  | eh per esempio l' [[axx]] seguente |
| TOA3008 960-1, 961-1 | 2 | `xxcci` | `xxccio` | X | X con lemma diverso da x |  | il [[xxcci]] il xx |
| TOA3008 714-6 | 1 | `xxismi` | `xxismo` | X | X con lemma diverso da x |  | che i giovani si abbandonano ai [[xxismi]] |
| BOD1005 114-22 | 1 | `xxxnari` | `xxxnari` | X | X con lemma diverso da x |  | allora noi abbiamo bisogno veramente di due [[xxxnari]] |

### 10.3 Lettere singole (25 righe)

Comprende lettere pronunciate e possibili inizi di parola.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| PBC007 112-1 | 1 | `c` | `c` | X | X con lemma diverso da x |  | ec~ [[c]] |
| BOA3015 284-4 | 1 | `f` | `f` | X | X con lemma diverso da x |  | che tipo suo fratello [[f]] è fa morire |
| KPC003 124-10 | 1 | `h` | `h` | X | X con lemma diverso da x |  | le luci che fanno tipo a~ e [[h]] asterisco |
| BOA3018 700-9; BOA3021 590-6; BOC1005 108-0; BOD1003 470-15; PBC007 513-4, 513-5, 621-4 | 7 | `l` | `l` | X | X con lemma diverso da x |  | altra poi esprimere q~ cioè qual a [[l]] è la mia opinione nel senso |
| BOA1017 40-5, 49-1, 97-0, 164-0, 181-0, 229-0; TOD1005 779-2 | 7 | `m` | `m` | X | X con lemma diverso da x |  | cioè avevo fatto no come [[m]] |
| BOA3015 244-1; TOA3008 1069-1 | 2 | `n` | `n` | X | X con lemma diverso da x |  | sì [[n]] non cambia niente praticamente sempre la stessa |
| PBC007 985-4 | 1 | `r` | `r` | X | X con lemma diverso da x |  | che lui è stato [[r]] mh |
| BOA1017 161-0; TOA3008 1571-3 | 2 | `s` | `s` | X | X con lemma diverso da x |  | [[s]] |
| KPC008 702-2 | 1 | `u` | `u` | X | X con lemma diverso da x |  | ah ah [[u]] |
| BOA3017 1084-0 | 1 | `u-` | `u-` | X | X con lemma diverso da x |  | [[u-]] una volta mi ricordo che abbiam d~ |
| KPC008 688-2 | 1 | `v` | `v` | X | X con lemma diverso da x |  | hai concorrenza [[v]] eh |

### 10.4 Nomi propri, parole straniere e termini tecnici (21 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| TOD1005bis 29-2 | 1 | `alan` | `alan` | X | X con lemma diverso da x |  | madha turid [[alan]] |
| TOD1005bis 591-0 | 1 | `cammella` | `cammella` | X | X con lemma diverso da x |  | [[cammella]] |
| BOA1025 51-3 | 1 | `cox` | `cox` | X | X con lemma diverso da x |  | sì la frequenza [[cox]] xx |
| BOD1004 460-25, 461-5 | 2 | `emme` | `emme` | X | X con lemma diverso da x |  | che prima c' è una cosiddetta attivazione [[emme]] due |
| BOD1011 176-4 | 1 | `gamia` | `gamia` | X | X con lemma diverso da x |  | il monoteismo vedete mono~ [[gamia]] mono~ teismo perché il riferimento diventa sempre |
| TOD1005bis 493-1 | 1 | `gindibu` | `Gindibu` | X | X con lemma diverso da x |  | comunque [[gindibu]] l' arabo |
| TOD1005bis 1066-0 | 1 | `hamza` | `hamza` | X | X con lemma diverso da x |  | [[hamza]] che però comunque |
| BOA3010 821-0 | 1 | `hashtag` | `hashtag` | X | X con lemma diverso da x |  | [[hashtag]] peperoni xxx |
| TOD1005bis 167-0 | 1 | `najd` | `Najd` | X | X con lemma diverso da x |  | [[najd]] sempre in arabia saudita |
| TOD1005 321-2 | 1 | `slash` | `slash` | X | X con lemma diverso da x |  | marocchino rabat [[slash]] xxx |
| PBC007 1265-1 | 1 | `stad` | `stad` | X | X con lemma diverso da x |  | terezin [[stad]] si chiama |
| TOA3010 511-1, 513-4 | 2 | `standard` | `standard` | X | X con lemma diverso da x |  | sub [[standard]] |
| BOD1011 1427-5; TOA3010 511-0, 513-3 | 3 | `sub` | `sub` | X | X con lemma diverso da x |  | sia nelle culture del eh [[sub]] india |
| TOD1005bis 342-9 | 1 | `sura` | `sura` | X | X con lemma diverso da x |  | pri~ la rivelazione della prima sura la [[sura]] del gru~ del grumo di sangue al |
| PBC007 1253-3, 1265-0 | 2 | `terezin` | `terezin` | X | X con lemma diverso da x |  | perché si chiama [[terezin]] |
| TOD1005bis 29-1 | 1 | `turid` | `turid` | X | X con lemma diverso da x |  | madha [[turid]] alan |

### 10.5 Parola intera ripetuta o ripresa (13 righe)

Selezione automatica: la stessa parola compare subito prima o dopo.

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| PBC007 904-2, 904-3, 904-4 | 3 | `au` | `au` | X | X con lemma diverso da x |  | raus rau [[au]] au au |
| TOD1005bis 39-3 | 1 | `dice` | `dice` | X | X con lemma diverso da x |  | in cui si [[dice]] si dice sempre la stessa cosa che |
| TOD1005bis 797-9 | 1 | `discendente` | `discendente` | X | X con lemma diverso da x |  | suo alfabeto che è un discendente antico [[discendente]] discendente di di di questo alfabeto qua |
| TOD1005bis 314-0, 875-1 | 2 | `la` | `la` | X | X con lemma diverso da x |  | [[la]] la questione da da questo punto di |
| TOD1005bis 432-13 | 1 | `non` | `non` | X | X con lemma diverso da x |  | poi se abbiamo proprio fortuna ma [[non]] non insomma non le ho citate |
| BOA3017 7-2 | 1 | `quattro` | `quattro` | X | X con lemma diverso da x |  | ma già [[quattro]] cioè quattro poi sono tanti |
| TOD1005bis 175-7 | 1 | `questo` | `questo` | X | X con lemma diverso da x |  | eh e poi altrettanto strani in [[questo]] questo dialetto dialetto uzbeko di bukhara invece |
| TOD1005bis 876-0 | 1 | `si` | `si` | X | X con lemma diverso da x |  | [[si]] si tramandava come una specie era forse |
| TOD1005bis 834-3 | 1 | `una` | `una` | X | X con lemma diverso da x |  | quindi non è [[una]] una definizione di parentela linguistica è semplicemente |
| TOD1005bis 435-2 | 1 | `viene` | `viene` | X | X con lemma diverso da x |  | a qualcuno [[viene]] viene un' altra idea |

### 10.6 Parole italiane intere (13 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| TOA3006 113-20 | 1 | `boh` | `boh` | X | X con lemma diverso da x |  | su l~ la mia (.) no quindi [[boh]] mi fa piacere che mia madre mio |
| BOD1005 1008-7 | 1 | `capite` | `capite` | X | X con lemma diverso da x |  | quale da quale quantificatore volete cominciare qui [[capite]] questi non sono quantificatori uno dentro l' |
| BOA3018 683-5 | 1 | `comunque` | `comunque` | X | X con lemma diverso da x |  | da oggi ti chiamo socs [[comunque]] |
| TOD1005bis 158-1 | 1 | `dice` | `dire` | X | X con lemma diverso da x |  | [[dice]] xx |
| BOA3001 768-24 | 1 | `dicevam` | `dicevam` | X | X con lemma diverso da x |  | che sembravi (.) tutte le volte che [[dicevam]] qualcosa ci facevi sembrare delle idiote |
| BOD1005 194-1 | 1 | `esitono` | `esitono` | X | X con lemma diverso da x |  | e [[esitono]] esa~ esistono al massimo due studenti |
| TOA3006 28-22 | 1 | `lor` | `lor` | X | X con lemma diverso da x |  | unione europea che praticamente ti dice che [[lor]] per |
| TOA3006 226-26 | 1 | `mandi` | `mandi` | X | X con lemma diverso da x |  | sono dei (.) concorsi di sceneggiatura che [[mandi]] la tua sceneggiatu~ cioè anche quelle minchiatine |
| TOA3006 113-19 | 1 | `quindi` | `quindi` | X | X con lemma diverso da x |  | proprio su l~ la mia (.) no [[quindi]] boh mi fa piacere che mia madre |
| BOA3001 599-3 | 1 | `sappiam` | `sappiam` | X | X con lemma diverso da x |  | e lei non [[sappiam]] più niente perché lei non ci dice |
| BOA3001 549-11 | 1 | `scema` | `scema` | X | X con lemma diverso da x |  | gli amici della sofia (.) perché sembro [[scema]] mh |
| TOD1005bis 331-2 | 1 | `seicentonovantadue` | `seicentonovantadue` | X | X con lemma diverso da x |  | eh (.) [[seicentonovantadue]] |
| BOA3021 1928-0 | 1 | `tetizzatori` | `tetizzatore` | X | X con lemma diverso da x |  | [[tetizzatori]] |

### 10.7 Frammenti e monosillabi (26 righe)

**Correzione di gruppo:**

| Occorrenze (conversazione token_id) | N | Forma | Lemma | UPOS | Motivo o proposta | Correzione | Contesto (primo caso) |
|---|---|---|---|---|---|---|---|
| BOA3018 700-8; BOD1001 632-3 | 2 | `a` | `a` | X | X con lemma diverso da x |  | dall' altra poi esprimere q~ cioè qual [[a]] l è la mia opinione nel senso |
| PBB004 618-4 | 1 | `de` | `de` | X | X con lemma diverso da x |  | più vecchia del eh [[de]] non è la |
| BOD1004 487-10; TOD1005bis 872-8 | 2 | `di` | `di` | X | X con lemma diverso da x |  | stress contengono delle proteine che legano il [[di]] erreennea |
| BOC1008 64-1 | 1 | `e` | `e` | X | X con lemma diverso da x |  | oppure [[e]] a~ o~ inoltre una sc~ la scala |
| KPC008 475-0 | 1 | `ese` | `ese` | X | X con lemma diverso da x |  | [[ese]] |
| BOA3010 321-3 | 1 | `gi` | `gi` | X | X con lemma diverso da x |  | mettete un ti [[gi]] |
| KPC008 640-4 | 1 | `igna` | `igno` | X | X con lemma diverso da x |  | uno che si chiama [[igna]] ignacy |
| BOD1005 515-13 | 1 | `la` | `la` | X | X con lemma diverso da x |  | ecco perché si fa la proof theory [[la]] proof theory è partita con delle ambizioni |
| BOD1011 920-0 | 1 | `ma` | `ma` | X | X con lemma diverso da x |  | [[ma]] in~ risponde semplicemente all' impulso del momento |
| BOD2018 28-2; KPC004 719-1; TOD1005 244-2 | 3 | `me` | `me` | X | X con lemma diverso da x |  | abbiamo sì [[me]] un prato c' è un grande prato |
| TOA3008 1906-0 | 1 | `na` | `na` | X | X con lemma diverso da x |  | [[na]] mh esce sempre da x è solo |
| KPC008 302-0 | 1 | `nca` | `nca` | X | X con lemma diverso da x |  | [[nca]] |
| BOD1004 392-22 | 1 | `ositutti` | `ositutto` | X | X con lemma diverso da x |  | e la necrosi classica e in mezzo [[ositutti]] questi tipi di morte programmata |
| BOA3010 336-8; BOA3021 1078-1 | 2 | `pa` | `pa` | X | X con lemma diverso da x |  | questi che siamo legalmente sposate e io [[pa]] altra incoerenza |
| PBC007 904-1 | 1 | `rau` | `rau` | X | X con lemma diverso da x |  | raus [[rau]] au au au |
| BOA3015 338-2 | 1 | `ta` | `ta` | X | X con lemma diverso da x |  | ma non [[ta]] da te quando |
| BOA3015 365-5, 365-8 | 2 | `tai` | `tai` | X | X con lemma diverso da x |  | no allora la m~ (.) [[tai]] no eh tai cazzo dico ((ride)) aspetta |
| TOD1005 1358-0 | 1 | `ti` | `ti` | X | X con lemma diverso da x |  | [[ti]] avete scritto la mail |
| KPC008 696-4 | 1 | `tà` | `tà` | X | X con lemma diverso da x |  | so con la natu~ [[tà]] e con la natura |
| KPC008 628-8 | 1 | `ve` | `vo` | X | X con lemma diverso da x |  | è carino però è una cosa molto [[ve]] beh secondo me parecchio utopica |

## 11. Stessa forma e UPOS, lemmi diversi

Molte sono ambiguità legittime (`OK`). Il contesto mostra un esempio del lemma meno frequente.

### 11.1 Ambiguità probabilmente legittime (15 coppie)

Lemmi diversi che possono essere entrambi giusti. Suggerimento: `OK`, controllando l’esempio.

**Correzione di gruppo:**

| Forma | UPOS | Lemmi (occorrenze) | Esempio del meno frequente | Correzione |
|---|---|---|---|---|
| `parti` | NOUN | `parte` 31, `parto` 2 | BOD1011 1619-5: permetta di eh avere dei [[parti]] migliori ecco noi vi facciam vedere |  |
| `fame` | NOUN | `fame` 10, `fama` 1 | BOA3004 9-5: mh ma io non ho [[fame]] |  |
| `file` | NOUN | `file` 9, `fila` 1 | BOD1001 689-11: testa vascia in mezzo alle du [[file]] di banchi ((legge)) |  |
| `morti` | NOUN | `morto` 6, `morte` 2 | BOD1004 392-9: diciamo un continuum di tipi di [[morti]] avendo come estremi l' apoptosi e |  |
| `sale` | NOUN | `sale` 7, `sala` 1 | TOD1016 722-9: poi in altri (.) in altre [[sale]] si ballavano |  |
| `doppia` | NOUN | `doppia` 4, `doppio` 1 | BOD2018 115-7: ci ho vissuto quattro anni in [[doppia]] |  |
| `mezza` | NOUN | `mezza` 2, `mezzo` 2 | BOA1010 553-14: è qui fino alle cinque e [[mezza]] se voi andate giù |  |
| `botta` | NOUN | `botta` 2, `botto` 1 | TOD1016 1464-2: unisce vari [[botta]] e risposta nella musicalità del verso |  |
| `fin` | ADP | `fino` 2, `fin` 1 | BOD2018 37-8: diciamo che io ho sempre vissuto [[fin]] da piccola con loro perché fan |  |
| `massima` | NOUN | `massima` 2, `massimo` 1 | KPC003 240-1: la [[massima]] a novanta la minima a sessantadue |  |
| `monti` | NOUN | `monti` 2, `monte` 1 | BOA3015 199-3: in mezzo ai [[monti]] o no |  |
| `mura` | NOUN | `mura` 2, `muro` 1 | PBB004 597-4: eh c' eran le [[mura]] attorno |  |
| `lancia` | NOUN | `lancia` 1, `lancio` 1 | BOA3001 1041-6: eh mh mh e la mia [[lancia]] perché ha tipo legola~ no e |  |
| `paghi` | NOUN | `paga` 1, `pago` 1 | BOA3021 1480-3: mi sa però [[paghi]] di meno anche tipo se lo |  |
| `puntine` | NOUN | `puntina` 1, `puntino` 1 | BOD1001 1270-11: abissinia e l' appizzò con le [[puntine]] da disegno supra la porta della |  |

### 11.2 Infinito contro forma flessa (17 coppie)

Si sovrappongono alle sezioni 2 e 3.

**Correzione di gruppo:**

| Forma | UPOS | Lemmi (occorrenze) | Esempio del meno frequente | Correzione |
|---|---|---|---|---|
| `so` | AUX | `essere` 4, `sapere` 2 | BOA3004 1282-2: io lo [[so]] fare molto meglio |  |
| `basato` | VERB | `basare` 2, `basato` 1 | BOA1025 31-0: [[basato]] sull' età genere (.) e |  |
| `guardate` | NOUN | `guardata` 2, `guardare` 1 | BOD1005 830-5: ecco io sto semplicemente dicendo [[guardate]] che c' è un utilizzo significativo |  |
| `immagino` | NOUN | `immagino` 2, `immaginare` 1 | BOA1010 333-0: [[immagino]] sì (.) sì sì |  |
| `spinto` | VERB | `spingere` 2, `spinto` 1 | BOA3021 1022-28: tocca come a dire mi ha [[spinto]] lui x tipo |  |
| `stampato` | VERB | `stampare` 2, `stampato` 1 | TOD1002 1765-5: è più vecchio del testo [[stampato]] in bastoncini |  |
| `abiti` | VERB | `abitare` 1, `abito` 1 | BOD2018 66-19: resti più nella zona dove dove [[abiti]] |  |
| `attraversato` | VERB | `attraversare` 1, `attraversato` 1 | PBC007 1013-4: dopo sono arrivati hanno [[attraversato]] il fiume il ponte era stato |  |
| `interessa` | NOUN | `intere` 1, `interessa` 1 | BOD2009 622-12: tenere è proprio perché non gli [[interessa]] di ridartelo cioè nel senso |  |
| `mangi` | NOUN | `mangiare` 1, `mangio` 1 | KPC003 226-15: troppo svieni se non man~ se [[mangi]] poco svieni (.) ma ammazzati scusa |  |
| `mostro` | VERB | `mostrare` 1, `mostro` 1 | BOA1025 74-11: trovo (.) esempi va bene lo [[mostro]] ma penso che in quello |  |
| `muta` | VERB | `mere` 1, `mutare` 1 | BOD1005 858-2: ma si [[muta]] nel suo xx mentre la conseguente |  |
| `poveretto` | VERB | `povereggere` 1, `poverettere` 1 | TOA3006 221-2: che io [[poveretto]] lui mi sta sempre a sentire |  |
| `presento` | VERB | `presentare` 1, `presentire` 1 | PBC007 1071-1: ti [[presento]] neri no non mi ricordo il |  |
| `quindicimila` | NUM | `quindicimila` 1, `quindicimilare` 1 | BOD2018 365-12: realtà di @abitantipaese ce ne sono [[quindicimila]] e non ce ne son più |  |
| `ragazzi` | VERB | `ragazzare` 1, `ragazzo` 1 | BOD1011 1390-4: è questa la differenza [[ragazzi]] |  |
| `scalinata` | NOUN | `scalinare` 1, `scalinata` 1 | BOA3001 1006-9: lo lancia (.) s~ giù dalla [[scalinata]] |  |

### 11.3 Grafie, accenti e nomi propri (14 coppie)

Da uniformare a una sola grafia.

**Correzione di gruppo:**

| Forma | UPOS | Lemmi (occorrenze) | Esempio del meno frequente | Correzione |
|---|---|---|---|---|
| `si` | ADV | `si` 3, `sì` 3 | BOD1001 912-0: [[si]] ma il direttore dice che gorgerino |  |
| `calorio` | PROPN | `Caloriu` 2, `Calorio` 1 | BOD1001 309-7: per san calogero il mio san [[calorio]] eh il santo protettore della mia |  |
| `dintorni` | NOUN | `dintorno` 2, `dintorni` 1 | PBB004 491-3: quando arrivi nei [[dintorni]] di bologna san luca è la |  |
| `francesca` | PROPN | `Francesco` 2, `Francesca` 1 | KPC001 165-5: o che chiedo anche a [[francesca]] |  |
| `nietzsche` | PROPN | `Nietzsche` 2, `Nietzesche` 1 | TOD1002 1107-2: il vecchio [[nietzsche]] vedete che ce~ cominciamo a citare |  |
| `noodles` | NOUN | `noodle` 2, `noodles` 1 | BOA3004 1111-8: sputato dentro al prossimo piatto di [[noodles]] senza verdure |  |
| `russell` | PROPN | `Russel` 2, `Russell` 1 | TOA3008 958-16: affrontato l' ha risolto logicamente bertrand [[russell]] |  |
| `ste` | PROPN | `Ste` 2, `Stefano` 1 | BOA3004 3-14: di due minuti con me e [[ste]] |  |
| `vabbe` | INTJ | `vabbè` 2, `vabbe` 1 | BOD1005 659-0: [[vabbe]] è centrale ecco è centrale |  |
| `ahh` | INTJ | `ah` 1, `ahh` 1 | BOA3001 320-0: [[ahh]] ((ride)) |  |
| `esseoesse` | NOUN | `S.O.S.` 1, `SOS` 1 | BOA3021 612-6: mi sembrava di essere diventato l' [[esseoesse]] dislessici |  |
| `et` | CCONJ | `e` 1, `et` 1 | BOA1005 111-1: e [[et]] al (.) e questo lo trova |  |
| `menu` | NOUN | `menu` 1, `menù` 1 | BOA3010 471-2: chiediamo il [[menu]] |  |
| `proteazoma` | NOUN | `proteasoma` 1, `proteazoma` 1 | BOD1004 260-15: di protezione delle proteine quindi al [[proteazoma]] soprattutto ma anche al lisosoma |  |

### 11.4 Altro (10 coppie)

**Correzione di gruppo:**

| Forma | UPOS | Lemmi (occorrenze) | Esempio del meno frequente | Correzione |
|---|---|---|---|---|
| `mo` | NOUN | `mo` 3, `modo` 1 | KPC004 286-0: [[mo]] t' ho detto mo deve de~ |  |
| `celeste` | ADJ | `celeste` 2, `celesto` 1 | TOD1016 1481-10: canta non si pasce di cibo [[celeste]] chi si pasce di cibo mortale |  |
| `della` | DET | `del` 2, `della` 1 | BOD2007 460-26: e poi c' è c' è [[della]] gente che insomma |  |
| `sai` | NOUN | `saio` 2, `sai` 1 | PBC007 780-2: siccome mh [[sai]] nelle nostre case non è che |  |
| `sole` | ADJ | `solo` 2, `sole` 1 | BOA3021 1212-7: magari son due cose che da [[sole]] non voglion dir niente (.) no |  |
| `vie` | NOUN | `via` 2, `vie` 1 | BOD2018 135-2: cioè le [[vie]] storiche sono |  |
| `attrici` | ADJ | `attore` 1, `attrico` 1 | BOA3001 1314-1: allora [[attrici]] (.) fammi pensà eh |  |
| `eddie` | NOUN | `eddia` 1, `eddie` 1 | BOA3001 1286-13: è innamorata di questo qui di [[eddie]] (.) sì | Eddie / PROPN — applicata a `wip/` |
| `esperta` | NOUN | `esperta` 1, `esperto` 1 | BOA3013 20-10: perché non è che sia questa [[esperta]] |  |
| `pe` | NOUN | `pa` 1, `pe` 1 | BOA3001 725-6: no comunque io glielo chiedo tanto [[pe]] sta' tranquilla |  |

## 12. Lemmi maiuscoli non PROPN

### 12.1 Nomi propri → PROPN (19 coppie)

Suggerimento: `PROPN`.

**Correzione di gruppo:**

| Lemma | UPOS | Righe | Conversazioni | Correzione |
|---|---|---|---|---|
| `Africa` | NOUN | 2 | TOD1005 | PROPN |
| `Dante` | NOUN | 2 | TOD1008 | PROPN |
| `America` | NOUN | 1 | BOA3021 | PROPN |
| `Copenaghen` | NOUN | 1 | BOA1010 | PROPN |
| `Daniel` | NOUN | 1 | BOD2009 | PROPN |
| `Dante` | ADP | 1 | TOD1008 | PROPN |
| `Egitto` | NOUN | 1 | TOD1005 | PROPN |
| `Gesù` | PRON | 1 | BOD1001 | PROPN |
| `Giovanna` | NOUN | 1 | BOD2005 | PROPN |
| `Gorgerino` | NOUN | 1 | BOD1001 | PROPN |
| `Leo` | NOUN | 1 | BOA3004 | PROPN |
| `Marietta` | NOUN | 1 | BOD1001 | PROPN |
| `Marocco` | NOUN | 1 | TOD1005 | PROPN |
| `Matteo` | NOUN | 1 | TOD1005bis | PROPN |
| `Monza` | NOUN | 1 | TOA3010 | PROPN |
| `Palermo` | NOUN | 1 | BOD2005 | PROPN |
| `Roma` | ADJ | 1 | TOA3006 | PROPN |
| `Sībawayh` | PRON | 1 | TOD1005bis | PROPN |
| `Thibaut` | NOUN | 1 | TOC1006 | PROPN |

### 12.2 Sigle (28 coppie)

Una sola decisione di convenzione (`NOUN` maiuscolo o altro).

**Correzione di gruppo:**

| Lemma | UPOS | Righe | Conversazioni | Correzione |
|---|---|---|---|---|
| `PDF` | NOUN | 7 | BOA3004, BOD1001 |  |
| `LS` | NOUN | 6 | BOA1001 |  |
| `DVD` | NOUN | 4 | BOD1001 |  |
| `MGF` | NOUN | 4 | BOD1011 |  |
| `CFU` | NOUN | 2 | BOD1004, BOD1011 |  |
| `LOL` | INTJ | 2 | BOA3010, BOD2009 |  |
| `ONG` | NOUN | 2 | BOD1011 |  |
| `ROS` | NOUN | 2 | BOD1004 |  |
| `RSA` | NOUN | 2 | PBB004 |  |
| `USB` | NOUN | 2 | BOD1001 |  |
| `A1` | NOUN | 1 | BOA1005 |  |
| `AMS` | NOUN | 1 | BOD1001 |  |
| `B1` | NOUN | 1 | BOA1005 |  |
| `B2` | NOUN | 1 | BOA1005 |  |
| `C1` | NOUN | 1 | BOA1005 |  |
| `CNR` | NOUN | 1 | BOA1009 |  |
| `DNA` | NOUN | 1 | BOD1004 |  |
| `IVA` | NOUN | 1 | BOA3004 |  |
| `LIM` | NOUN | 1 | BOD1011 |  |
| `PC` | NOUN | 1 | BOA3021 |  |
| `RNA` | NOUN | 1 | BOD1004 |  |
| `S.O.S.` | NOUN | 1 | BOA3017 |  |
| `SD` | NOUN | 1 | BOA3013 |  |
| `SMS` | NOUN | 1 | TOD1002 |  |
| `SOS` | NOUN | 1 | BOA3021 |  |
| `SVO` | NOUN | 1 | BOC1008 |  |
| `TDP` | NOUN | 5 | BOD1004 | OK |
| `TDP` | PRON | 1 | BOD1004 | NOUN |

### 12.3 L2 (2 coppie)

**Correzione di gruppo:**

| Lemma | UPOS | Righe | Conversazioni | Correzione |
|---|---|---|---|---|
| `L2` | NOUN | 19 | BOA1001, BOA1002, BOA1003, BOA1004, BOA1005, BOA1007, BOA1009, BOA1012 |  |
| `L2` | ADJ | 17 | BOA1001 |  |

### 12.4 Titoli di opere e parole straniere (15 coppie)

Per i titoli la decisione in sezione 13 è `PROPN`.

**Correzione di gruppo:**

| Lemma | UPOS | Righe | Conversazioni | Correzione |
|---|---|---|---|---|
| `Dark` | ADJ | 10 | BOA3010 |  |
| `Fragmenta` | NOUN | 9 | TOD1008 |  |
| `Canzoniere` | NOUN | 8 | TOD1008 |  |
| `Commedia` | NOUN | 4 | TOD1002, TOD1008 |  |
| `English` | NOUN | 3 | BOA1010 |  |
| `De` | ADP | 1 | TOD1008 |  |
| `Divina` | PRON | 1 | BOA3021 |  |
| `English` | ADJ | 1 | BOA1010 |  |
| `Fragmenta` | VERB | 1 | TOD1008 |  |
| `German` | ADJ | 1 | BOA1010 |  |
| `God` | NOUN | 1 | BOA3004 |  |
| `Italian` | ADJ | 1 | BOA1010 |  |
| `Kurkh` | NOUN | 1 | TOD1005bis |  |
| `Souls` | NOUN | 1 | BOA3010 |  |
| `Spanish` | ADJ | 1 | BOA1010 |  |

## 13. Convenzioni e decisioni aperte

### Annotazione

- [x] `fare` causativo: `VERB` o `AUX`? Ora 2940 `VERB` e 51 `AUX`. > VERB — **applicato a `wip/` e linee guida**
- [x] `bisognare`: ora 58 `VERB` e 6 `AUX`. > VERB — **applicato a `wip/` e linee guida**
- [x] Participi usati come aggettivi: lemma participio o infinito? Circa 185 `ADJ` hanno un lemma che finisce come un infinito (conteggio automatico). > ADJ > lemma: participio — **applicato a `wip/` e linee guida**
- [x] Superlativi: il lemma conserva `-issimo` o torna alla base? > torna alla base — **applicato; resta `fortissimo`, nome musicale in TOD1016**
- [x] Diminutivi: conservarli sempre nel lemma? Nelle ultime note sì (`pezzettino`, `gattino`), altrove no (`disegnino` → `disegno`). > il diminutivo resta nel lemma — **applicato; l’accrescitivo `macchinone` non è stato toccato**
- [x] Titoli (*Sister Act*, *Grey's Anatomy*): restano `X` o ogni parola riceve il suo UPOS? > PROPN — **applicato a *Sister Act* e *Grey’s Anatomy***

Le decisioni applicate sono nella FAQ delle linee guida (`docs/modules/ROOT/pages/faq.adoc`).

### Progetto

- [x] Code variation: escludere dall'addestramento tutte le unità, o solo quelle con dialetto? > tutte — **deciso: si escludono tutte le unità**
- [x] I 59 file sono gold? > sì — **confermato**
- [x] Split (S-A–S-E nel piano), macchina remota e trasferimento dei dati, chi lancia gli esperimenti e chi controlla gli errori. > è ok per ora — **va bene per ora**

Le righe con lemma o UPOS vuoto e le sottorighe incoerenti nelle unità con `code_variation` sono ora escluse dal controllo (`src/report_incoerenze.py`).

## 14. Fuori da `wip/` (moduli)

- [ ] **KIP, `dev`: non fare push prima della correzione.** I TSV di quattro conversazioni hanno testi scritti su unità sbagliate. `wip/` è già allineato alla numerazione originale. > fallo — **non ancora fatto:** l’esecuzione sul modulo è stata bloccata dal controllo dei permessi. La procedura è provata su un clone ed è in `src/correggi_modulo_kip.sh`.
  Per ciascuna: ripristinare il TSV alla versione precedente al commit indicato, rigenerare le patch dal CSV attuale con `make_patch.py`, applicarle (poi la `.pos.patch`) e lanciare `sync.py`. Prima salvare le modifiche non committate del modulo.

  | Conversazione | Commit della patch errata |
  |---|---|
  | BOA3018 | `c548bbe` |
  | BOA3021 | `e2be2f0` |
  | TOA1006 | `eca9fc0` |
  | TOC1006 | `3bbff0e` |

- [ ] TSV di BOC1001 (`55-9`) e TOA3008 (`936-15`): due speaker nella stessa unità. > sistema — **non ancora fatto:** incluso nello stesso script.
- [ ] Riportare nei moduli le correzioni di trascrizione fatte dopo le patch (per esempio `booleani` in BOD1005). > dopo
- [x] In `../tools` ci sono modifiche non committate: controllo delle unità (`unit_check.py`) e numerazione deterministica. > committa — **commit `0ee18f5` sul branch `controllo-unita` (senza push)**
