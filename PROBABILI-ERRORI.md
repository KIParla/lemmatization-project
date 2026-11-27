# Probabili errori in `wip/`

Controllo del 2026-11-27 con criteri diversi da quelli degli altri report: lessico Morph-it!, compatibilità tra forma, lemma e UPOS, confronto tra `form` e `span`. Ho letto gli elenchi e tolto i falsi positivi più evidenti, ma **sono ipotesi, non errori accertati**. Il controllo non è completo: un errore plausibile secondo il lessico non viene trovato. Righe in unità con `code_variation` escluse.

Compila «Correzione» (`lemma / UPOS`, `OK` per lasciare invariato, `proposta` per accettarla).

## Riepilogo

| Sezione | Righe |
|---|---|
| 1. Lemmi con probabile refuso o parola inesistente | 106 |
| 2. Verbi coniugati annotati come nomi o aggettivi | 43 |
| 3. VERB con un lemma che non è un infinito | 73 |
| 4. UPOS probabilmente sbagliato | 81 |
| 5. Forma completata rispetto allo span | 43 |
| 6. Punteggiatura rimasta in form o lemma | 13 |
| 7. Forma e span diversi per altre ragioni | 115 |
| 8. Segnaposto scritti come `[TOWN_NAME]`, non contati prima | 30 |

## 1. Lemmi con probabile refuso o parola inesistente

Dal confronto con il lessico, selezionati a mano. «controllare»: il lemma non è plausibile ma non so quale sia quello giusto. Dove indico anche la forma, controllare pure la trascrizione.

| Conversazione | token_id | Forma | Lemma | UPOS | Proposta | Contesto | Correzione |
|---|---|---|---|---|---|---|---|
| BOA3010 | 571-12 | `affetto` | `affigente` | VERB | affetto / ADJ | test per verificare se sei~ se sei [[affetto]] da questa malattia o no | |
| TOA3006 | 278-22 | `america` | `americo` | ADJ | America / PROPN | quest' anno per suicide squad però in [[america]] sono andati certo nel senso | |
| TOA3006 | 333-4 | `andrea` | `andreo` | ADJ | Andrea / PROPN | è già qualcosa invece [[andrea]] l' ha vissuto come un eh però | |
| PBC007 | 858-4 | `apè` | `apere` | VERB | controllare | c' erano anche questi [[apè]] | |
| BOA3004 | 1475-15 | `attrattissime` | `attratte` | ADJ | attratto | una merda però le masse (.) sono [[attrattissime]] da queste cose qui | |
| BOA3001 | 1314-1 | `attrici` | `attrico` | ADJ | attore | allora [[attrici]] (.) fammi pensà eh | |
| BOA3021 | 1700-15 | `baccchette` | `baccchetta` | NOUN | bacchetta (anche forma) | le abbiamo trovate lì c' erano due [[baccchette]] così no | |
| BOA3001 | 655-1 | `baci` | `baco` | ADJ | bacio | cuori [[baci]] | |
| BOA3001 | 1499-2 | `begli` | `beglio` | NOUN | bello | ha dei [[begli]] occhi ma | |
| BOA3001 | 1145-6 | `bellatrix` | `bellatridecimo` | ADJ | Bellatrix / PROPN | la mamma di charlie (.) è [[bellatrix]] ((ride)) | |
| BOA3001 | 1458-0 | `berlusconi` | `berluscone` | NOUN | Berlusconi / PROPN | [[berlusconi]] (.) mafia | |
| BOA3001 | 1589-1 | `boni` | `bone` | NOUN | buono | mh [[boni]] ((ride)) | |
| BOA3017 | 756-8 | `calze` | `calzo` | NOUN | calza | tutti vola tutti per aria con le [[calze]] tutte colorate | |
| BOA3001 | 1108-11 | `caraibi` | `caraibo` | NOUN | Caraibi / PROPN | (.) anche in ehm (.) pirati dei [[caraibi]] | |
| BOD2018 | 93-5 | `cavoli` | `cavole` | NOUN | cavolo | cioè preferisco spostarmi per i [[cavoli]] miei senza stare sempre agli altri | |
| BOA3001 | 825-6 | `centodieci` | `centodiece` | NOUN | centodieci | sì (.) si è laureata con [[centodieci]] e lode | |
| TOA3006 | 253-17 | `centodieci` | `centodiece` | NOUN | centodieci | faccio la magistrale cen~ voglio uscire con [[centodieci]] | |
| TOD1005 | 567-3 | `certe` | `crire` | VERB | controllare | perché ci son [[certe]] parole simili all' italiano | |
| BOA3001 | 1145-3 | `charlie` | `charlia` | NOUN | Charlie / PROPN | la mamma di [[charlie]] (.) è bellatrix ((ride)) | |
| BOD2005 | 314-10 | `coinqilini` | `coinqilino` | NOUN | coinquilino (anche forma) | partire dai commercianti e a finire ai [[coinqilini]] | |
| BOD1005 | 304-4 | `compelssa` | `compelsso` | ADJ | complesso | la costruzione linguistica più [[compelssa]] | |
| BOA1008 | 66-1 | `comunicherò` | `comunicherare` | VERB | comunicare | quindi [[comunicherò]] | |
| BOA3015 | 151-2 | `convita` | `convire` | VERB | convinto (forma: convinta?) | comunque son [[convita]] che ness~ c' è nessun lavoro ti | |
| BOA3004 | 1283-3 | `convivence` | `$convivence` | NOUN | convivenza | come va la [[convivence]] | |
| BOC1001 | 147-3 | `crebbero` | `creare` | VERB | crescere | biblioteche che presto [[crebbero]] siamo in età moderna siamo in epoca | |
| TOD1008 | 1483-2 | `destignati` | `destinato` | ADJ | forma: destinati? | i manoscritti [[destignati]] alla pubblicazione | |
| TOA3008 | 1933-19 | `diffiicile` | `diffiicle` | ADJ | difficile | esce dallo stesso buco anche se è [[diffiicile]] capire | |
| BOA3001 | 1275-8 | `eddie` | `eddia` | NOUN | Eddie / PROPN | a me per dire piace molto anche [[eddie]] redmayne | |
| BOD1005 | 746-0 | `enne` | `enere` | VERB | enne / NOUN | [[enne]] e o | |
| BOA3017 | 1131-1 | `erobistiche` | `erobistico` | ADJ | erboristico (anche forma) | scienze [[erobistiche]] | |
| BOA3015 | 256-2 | `estate` | `estato` | ADJ | estate / NOUN | e quest' [[estate]] ehm quest' estate m~ lui ha conosciuto | |
| BOA3001 | 910-5 | `firenze` | `firenza` | NOUN | Firenze / PROPN | e anche un po' di [[firenze]] | |
| PBC007 | 1271-2 | `fotografi` | `fotografio` | ADJ | fotografo | anche pittori [[fotografi]] | |
| BOD2007 | 597-7 | `frequenìnti` | `frequenìre` | VERB | frequentare (controllare la forma) | e ci sono anche dei locali che [[frequenìnti]] o con cui | |
| BOA3001 | 368-6 | `gia` | `giare` | VERB | già / ADV | intanto ha trentacinque anni (.) che [[gia]] lì | |
| TOD1008 | 1939-0 | `giustapposte` | `giustapposta` | ADJ | giustapposto | [[giustapposte]] | |
| TOA3006 | 82-10 | `haii` | `haire` | VERB | avere | hai i ventitré di musica eh c' [[haii]] quei votini del cazzo di tecniche delle | |
| TOD1005bis | 212-4 | `inizi` | `inizo` | NOUN | inizio | proto vuol dire degli [[inizi]] | |
| BOD2009 | 623-2 | `interessa` | `intere` | NOUN | interessare / VERB | non gli [[interessa]] non ha educazione nei rapporti con le | |
| TOA3006 | 136-17 | `isa` | `iso` | ADJ | controllare | ha più possibilità di entrare a perché [[isa]] ha un curriculum buo~ cioè ha fatto | |
| TOA3006 | 141-43 | `isa` | `iso` | ADJ | controllare | io che mi ha preso mia mamma [[isa]] l' ha fatta di regia | |
| BOA3001 | 1417-5 | `jumanji` | `jumanjo` | NOUN | Jumanji / PROPN | anche quello che ha fatto [[jumanji]] | |
| TOD1005 | 782-7 | `liguistica` | `liguistico` | ADJ | linguistico (anche forma) | limitato nello spazio cioè u~ una varietà [[liguistica]] circoscritta | |
| BOA3001 | 464-2 | `lina` | `linare` | VERB | controllare | allora aspe~ [[lina]] perdonami però vabbè giusto per farci due | |
| BOA1001 | 746-3 | `lingusitici` | `lingusitico` | ADJ | linguistico (anche forma) | perché sui profili [[lingusitici]] secondo me può trovare delle delle informazioni | |
| BOA1001 | 531-12 | `lingustica` | `lingustico` | ADJ | linguistico (anche forma) | che (.) sono fondamentalmente di di educazione [[lingustica]] integrata | |
| KPN014 | 181-1 | `liscissimi` | `lisci` | ADJ | liscio | sono [[liscissimi]] | |
| BOA1001 | 556-7 | `materali` | `materale` | NOUN | materiale (anche forma?) | ecco lì ci sar~ ci sono diversi [[materali]] nel corso degli anni insomma | |
| BOA3001 | 1473-9 | `megan` | `meganto` | ADJ | Megan / PROPN | attrici al mio ragazzo gli piace (.) [[megan]] fox | |
| BOA3001 | 1491-3 | `megan` | `meganto` | ADJ | Megan / PROPN | sì (.) ma [[megan]] fox è un po' un troione | |
| BOA3001 | 1419-2 | `merto` | `mrire` | VERB | controllare | che è [[merto]] l' anno sc~ | |
| TOD1005 | 1378-6 | `muta` | `mere` | VERB | muto / ADJ | e anche se la carta è [[muta]] voi sapete tutti che paesi sono quei | |
| KPC004 | 760-2 | `na` | `nare` | VERB | controllare | ((canta)) tu [[na]] nare il cielo inglese | |
| BOA3001 | 224-0 | `ndo` | `re` | VERB | dove / ADV | [[ndo]] sei (.) via | |
| BOA3001 | 926-0 | `ohi` | `oo` | NOUN | ohi / INTJ | [[ohi]] jesus | |
| BOA3001 | 1564-1 | `ohi` | `oo` | ADJ | ohi / INTJ | però [[ohi]] xxxx un è che uno va a | |
| BOA3001 | 613-0 | `onde` | `ondere` | VERB | controllare | [[onde]] evitare problemi (.) che se lei lo | |
| BOA3001 | 1564-10 | `pe` | `po` | ADJ | controllare | un è che uno va a giro [[pe]] i paese senza maglia | |
| BOA3001 | 1643-2 | `pe` | `pa` | NOUN | controllare | qualcuno muore [[pe]] fo~ | |
| BOA3001 | 1480-10 | `piaccia` | `piacciare` | VERB | piacere | probabile che una bellissima a me non [[piaccia]] e che una che non piace a | |
| BOD2018 | 248-6 | `piaccia` | `piacciare` | VERB | piacere | cioè nel senso per quanto mi [[piaccia]] la tranquillità e la serenità non mi | |
| BOA3001 | 792-19a | `pir` | `pire` | VERB | controllare | non so di animali fantastici sembravamo due [[pirla]] | |
| BOD2018 | 291-3 | `pochissimi` | `pochissimare` | ADJ | pochissimo | perché non ma [[pochissimi]] perché non | |
| BOD2009 | 462-4 | `potevi` | `poteve` | ADJ | potere / AUX o VERB | ingegneria informatica infatti cioè [[potevi]] scegliertene una (.) no | |
| PBC007 | 875-12 | `poveretto` | `povereggere` | VERB | poveretto / NOUN o ADJ | e mi ricordo anche mio padre che [[poveretto]] alla sera | |
| TOA3006 | 221-2 | `poveretto` | `poverettere` | VERB | poveretto / NOUN o ADJ | che io [[poveretto]] lui mi sta sempre a sentire che | |
| PBC007 | 1071-1 | `presento` | `presentire` | VERB | presentare | ti [[presento]] neri no non mi ricordo il nome | |
| TOA3006 | 354-0 | `presuntuosetti` | `presuntuosettere` | VERB | presuntuosetto / ADJ | [[presuntuosetti]] eh eh | |
| BOD1003 | 795-10 | `quarantadrammi` | `quarantadrammo` | NOUN | controllare divisione | a bologna ci son stati più di [[quarantadrammi]] c' è stato il record (.) però | |
| PBC007 | 846-8 | `quattordici` | `quattordice` | NOUN | quattordici | tredici quattor~ noi eravamo ancora bambine tredici [[quattordici]] eravamo bambine però | |
| TOA3006 | 133-3 | `queste` | `quedere` | VERB | questo / PRON | e quindi sono [[queste]] le cose da fare | |
| BOD1011 | 69-2 | `ragazzi` | `ragazzare` | VERB | ragazzo / NOUN | le valigie [[ragazzi]] mettetele più in qua perché lì proprio | |
| BOD1011 | 1662-1 | `raggazzi` | `raggazzo` | NOUN | ragazzo (anche forma) | bene [[raggazzi]] ci vediamo (.) mercoledì | |
| BOD2009 | 410-14 | `rapporto` | `rapporgere` | VERB | rapporto / NOUN | il primo anno abbiamo smesso di averci [[rapporto]] con lui | |
| TOA1006 | 261-1 | `rappresentaizoni` | `rappresentaizone` | NOUN | rappresentazione (anche forma) | le [[rappresentaizoni]] popolari | |
| BOA3010 | 523-1 | `re` | `are` | VERB | controllare | you' [[re]] both smart cioè you' re both smart | |
| BOA3010 | 523-6 | `re` | `are` | VERB | controllare | you' re both smart cioè you' [[re]] both smart and funny | |
| PBC007 | 717-2 | `recortai` | `recorte` | VERB | controllare | della guerra [[recortai]] raccontai dei bombardamenti | |
| BOA3001 | 1275-9 | `redmayne` | `redmayno` | ADJ | Redmayne / PROPN | me per dire piace molto anche eddie [[redmayne]] | |
| TOA3006 | 272-15 | `regà` | `rege` | VERB | ragazzo / NOUN | perché gli i giovani se ne vanno [[regà]] io non voglio andarmene | |
| TOD1005 | 765-0 | `ricodiamoci` | `ricodiamoci` | VERB | ricordare+ci (forma composta) | [[ricodiamoci]] questa | |
| TOA3006 | 155-24 | `rossi` | `ruotere` | VERB | Rossi / PROPN | sbagliato io gli ho detto ma eh [[rossi]] mi infatti lui t~ io ti ho | |
| BOA3001 | 1004-3 | `scalinata` | `scalinare` | NOUN | scalinata | c' è una [[scalinata]] | |
| BOA3021 | 1570-17 | `scarpre` | `scarpra` | NOUN | scarpa (anche forma) | ((ride)) mi mettevo su strisciando con le [[scarpre]] | |
| BOA3001 | 382-5 | `sissima` | `so` | ADJ | sì / INTJ | però io ero innamorata per~ [[sissima]] di lui | |
| BOA1009 | 118-7 | `sordi` | `sorde` | ADJ | sordo | ho un amico che ha i genitori [[sordi]] e lui è udente per cui posso | |
| BOA1009 | 152-20 | `sordi` | `sordare` | VERB | sordo / ADJ o NOUN | di lingua dei segni di insegnanti sia [[sordi]] che udenti | |
| TOA3006 | 339-13 | `stefania` | `stefanio` | NOUN | Stefania / PROPN | (.) che ti ho fatto parlare con [[stefania]] e sono stracontenta | |
| TOA3008 | 277-9 | `stronzissime` | `stronze` | ADJ | stronzo | si sono cominciate a fare delle domande [[stronzissime]] | |
| BOA3001 | 1102-2 | `stupendo` | `stupere` | VERB | stupendo / ADJ | cioè è [[stupendo]] xxx | |
| TOA3008 | 1470-3 | `sui` | `suus` | ADJ | sui (latino: sui generis?) | va bene molto [[sui]] generis | |
| TOA3008 | 1474-0 | `sui` | `suus` | ADJ | sui (latino: sui generis?) | [[sui]] generis | |
| PBC007 | 1255-5 | `teresa` | `tereso` | ADJ | Teresa / PROPN | teresa d' austria l' imperatrice [[teresa]] d' austria | |
| TOA3006 | 86-13 | `totto` | `turre` | VERB | controllare | perché io avevo preso (.) ven~ (.) [[totto]] di una parte ventotto (.) e diciotto | |
| BOA3001 | 386-5 | `trantasei` | `trantaseo` | ADJ | trentasei (anche forma) | grandissimo lui ne aveva tipo [[trantasei]] | |
| PBC007 | 1203-1 | `treblinka` | `treblinko` | ADJ | Treblinka / PROPN | ma [[treblinka]] è un mucchio di sassi | |
| TOA3006 | 96-12 | `trenta` | `trento` | NOUN | trenta / NUM (controllare UPOS) | comunque lei lei aveva una quantità di [[trenta]] e lode che era a~ allucinante dici | |
| TOD1005 | 1443-8 | `uffiiali` | `uffiiale` | ADJ | ufficiale (anche forma) | ha l' arabo fra le sue lingue [[uffiiali]] dove | |
| TOA3006 | 89-33 | `venti` | `vente` | ADJ | venti / NUM | ventotto boh cioè eh me~ dammi almeno [[venti]] da~ e che dai e dai cioè | |
| TOA3006 | 70-14 | `ventisette` | `ventisetta` | NOUN | ventisette | ventisette ed è già come prendere trenta [[ventisette]] | |
| TOA3006 | 102-34 | `ventisette` | `ventisetta` | NOUN | ventisette | alla fine se me lo arrotondi a [[ventisette]] (.) cioè | |
| BOA3010 | 364-1 | `veronica` | `veronico` | ADJ | Veronica / PROPN | e [[veronica]] tipo è preoccupata perché sono razzisti | |
| BOD2018 | 287-12 | `vorrò` | `vorere` | VERB | volere | mia vita a [TOWN_NAME] e non lo [[vorrò]] mai fare perché | |
| BOD1005 | 593-7 | `vuoto` | `vuore` | VERB | vuoto / ADJ | supponiamo che l' insieme delta uno sia [[vuoto]] a noi ci interessa l' aspetto concettuale | |
| BOA3001 | 1394-0 | `whoopi` | `whoopo` | NOUN | Whoopi / PROPN | [[whoopi]] goldberg (.) anche a me | |
| TOA3010 | 322-6 | `wifi` | `wifo` | NOUN | wifi | ho difficoltà ogni volta agganciarmi al [[wifi]] del dell' uni | |

## 2. Verbi coniugati annotati come nomi o aggettivi

| Conversazione | token_id | Forma | Lemma | UPOS | Proposta | Contesto | Correzione |
|---|---|---|---|---|---|---|---|
| TOD1016 | 340-4 | `andar` | `andare` | NOUN | andare / VERB | ma specialmente con l' [[andar]] del tempo | |
| TOA3006 | 364-4 | `avevi` | `avere` | NOUN | avere / VERB | ah ma me l' [[avevi]] anche già detto solo che mi | |
| KPC003 | 578-1 | `butto` | `buttare` | NOUN | buttare / VERB | mi [[butto]] | |
| TOA3006 | 99-0 | `capisci` | `capisce` | NOUN | capire / VERB | [[capisci]] non eh no | |
| BOD2009 | 589-6 | `capivi` | `capivo` | NOUN | capire / VERB | già quando ci eravamo presentati lo [[capivi]] che il classico cagacazzo cioè nel senso | |
| PTA002 | 12-2 | `conosci` | `conosce` | NOUN | conoscere / VERB | che lingue [[conosci]] | |
| KPC001 | 247-8 | `devi` | `deve` | ADJ | dovere / VERB o AUX | è meglio perché se arrivi prestissimo poi [[devi]] aspetta le una | |
| TOA3006 | 75-0 | `devi` | `devo` | NOUN | dovere / VERB o AUX | [[devi]] per forz~ forza prendere | |
| BOA3001 | 666-1 | `dissi` | `disso` | NOUN | dire / VERB | glielo [[dissi]] guarda | |
| KPC003 | 166-2 | `dormo` | `dormire` | NOUN | dormire / VERB | così non [[dormo]] | |
| BOA3004 | 716-6 | `eri` | `ero` | ADJ | essere / AUX o VERB | e l' anno scorso tu dov' [[eri]] | |
| BOD2005 | 459-1 | `eri` | `essere` | NOUN | essere / VERB | ah [[eri]] tu non l' avevo visto | |
| BOD1005 | 1022-3 | `esiste` | `esista` | NOUN | esistere / VERB | dall' ultimo dall' [[esiste]] zeta che è conseguente dell' implicazione benissimo | |
| TOA3010 | 5-6 | `fatta` | `fare` | NOUN | fare / VERB | no che ne esiste proprio una [[fatta]] così | |
| BOD1005 | 830-5 | `guardate` | `guardare` | NOUN | guardare / VERB | ecco io sto semplicemente dicendo [[guardate]] che c' è un utilizzo significativo di | |
| KPN014 | 122-4 | `hai` | `avere` | NOUN | avere / VERB | ve ma (.) l' [[hai]] | |
| BOA1010 | 333-0 | `immagino` | `immaginare` | NOUN | immaginare / VERB | [[immagino]] sì (.) sì sì | |
| TOD1005 | 122-17 | `inizierei` | `iniziereo` | NOUN | iniziare / VERB | della lezione però alle due e dieci [[inizierei]] | |
| TOA1006 | 39-1 | `inserisco` | `inserire` | NOUN | inserire / VERB | la [[inserisco]] un~ una piccola parte proprio una (.) | |
| BOA3017 | 1165-11 | `interrompo` | `interrompere` | NOUN | interrompere / VERB | si sta per scaricare il telefono quindi [[interrompo]] qua | |
| TOA3006 | 162-7 | `mandi` | `mando` | NOUN | mandare / VERB | che tu (.) vai (.) cioè gli [[mandi]] la sceneggiatura o il cortometraggio | |
| KPC003 | 95-1 | `mangi` | `mangiare` | NOUN | mangiare / VERB | la [[mangi]] lì per pran~ | |
| KPC003 | 226-15 | `mangi` | `mangio` | NOUN | mangiare / VERB | mangi troppo svieni se non man~ se [[mangi]] poco svieni (.) ma ammazzati scusa eh | |
| PBC007 | 892-13 | `occupata` | `occupare` | NOUN | occupare / VERB | occupata prima dai tedeschi e poi dopo [[occupata]] | |
| BOA3001 | 520-3 | `odieresti` | `odieresto` | NOUN | odiare / VERB | saresti cioè la [[odieresti]] lei o così (.) sì | |
| TOA3006 | 150-12 | `pensa` | `penso` | ADJ | pensare / VERB | cuore lei proprio cioè lei dice cose [[pensa]] che bello se io te e lucio | |
| BOA3021 | 1890-2 | `pensi` | `penso` | ADJ | pensare / VERB | tanto dove [[pensi]] che eh dove pensate che and~ che | |
| TOA3006 | 323-36 | `piantati` | `piantare` | NOUN | piantare / VERB | non farlo bisogno vuol dire stare fermi [[piantati]] a terra | |
| BOD1011 | 80-0 | `presumo` | `presumere` | NOUN | presumere / VERB | [[presumo]] che si possa alzare il volume da | |
| BOA3001 | 1683-6 | `rimani` | `rimano` | ADJ | rimanere / VERB | quella del signore degli anelli cioè [[rimani]] io io ogni volta sono così davanti | |
| BOA3001 | 1703-12 | `rimani` | `rimano` | NOUN | rimanere / VERB | cedric ti prego non andare a twilight [[rimani]] con noi | |
| TOD1005 | 499-2 | `rispondete` | `rispondeto` | ADJ | rispondere / VERB | classe (.) [[rispondete]] | |
| BOA3012 | 137-2 | `riuscissi` | `riuscire` | NOUN | riuscire / VERB | ma guarda [[riuscissi]] a dormire un po' di più io | |
| BOA3001 | 336-17 | `rompi` | `rompo` | NOUN | rompere / VERB | (.) dici scocci da noi vuol dire [[rompi]] (.) sì | |
| KPN014 | 126-0 | `saran` | `essere` | NOUN | essere / VERB | [[saran]] rimasti contenti | |
| TOD1002 | 1779-0 | `scusi` | `scusare` | NOUN | scusare / VERB | [[scusi]] professore | |
| TOA3008 | 62-1 | `somiglia` | `somiglio` | NOUN | somigliare / VERB | le [[somiglia]] tantissimo hai visto come fa | |
| BOA1001 | 620-12 | `trova` | `trovo` | NOUN | trovare / VERB | riflessione è stata già fatta e la [[trova]] | |
| BOA3015 | 40-2 | `trovi` | `trovare` | NOUN | trovare / VERB | se le [[trovi]] costano così costano quello | |
| BOA3021 | 2076-8 | `trovi` | `trove` | NOUN | trovare / VERB | comunque i medici una seria non le [[trovi]] | |
| BOC1001 | 95-1 | `troviamo` | `trovare` | NOUN | trovare / VERB | vi [[troviamo]] all' interno (.) eh numerose miniature cioè | |
| PBC007 | 1246-3 | `visiti` | `visito` | NOUN | visitare / VERB | che tu lo [[visiti]] andando a praga | |
| TOD1005 | 148-2 | `volete` | `volere` | NOUN | volere / VERB | se le [[volete]] | |

## 3. VERB con un lemma che non è un infinito

Spesso participi con il participio come lemma: va scelto l’infinito, oppure l’UPOS è ADJ o NOUN. La proposta viene dal lessico.

| Conversazione | token_id | Forma | Lemma | UPOS | Proposta | Contesto | Correzione |
|---|---|---|---|---|---|---|---|
| KPN014 | 524-1 | `abba` | `abbastanza` | VERB | controllare lemma e UPOS | eh [[abba]] | |
| BOD2018 | 66-19 | `abiti` | `abito` | VERB | abitare | o resti più nella zona dove dove [[abiti]] | |
| BOA3004 | 1536-0 | `accusato` | `accusato` | VERB | accusare | [[accusato]] | |
| BOA1015 | 138-7 | `agguerrita` | `agguerrito` | VERB | agguerrire | esatto e lei poi è molto più [[agguerrita]] quindi per ogni cosa subito alza la | |
| TOA3008 | 449-11 | `agitato` | `agitato` | VERB | agitare | mi sono accorto dopo perché ero proprio [[agitato]] no | |
| BOA3016 | 60-1 | `ale` | `Ale` | VERB | controllare lemma e UPOS | cioè [[ale]] è da mo che mi raccontava che | |
| TOC1006 | 75-25 | `animato` | `animato` | VERB | animare | che ha vita nel (.) che è [[animato]] dallo spirito del popolo e così via | |
| PBC007 | 1013-4 | `attraversato` | `attraversato` | VERB | attraversare | dopo sono arrivati hanno [[attraversato]] il fiume il ponte era stato | |
| BOD2005 | 366-17 | `ballarò` | `Ballarò` | VERB | controllare lemma e UPOS | attrazione difatti sono tantissimi i turisti nel [[ballarò]] | |
| BOA1025 | 31-0 | `basato` | `basato` | VERB | basare | [[basato]] sull' età genere (.) e | |
| BOA3010 | 1088-1 | `bastardi` | `bastardo` | VERB | controllare lemma e UPOS | che [[bastardi]] | |
| TOD1008 | 254-1 | `beatrice` | `Beatrice` | VERB | controllare lemma e UPOS | quando [[beatrice]] lo incontra alla fine del purgatorio | |
| BOD1005 | 836-7 | `bi` | `bi` | VERB | controllare lemma e UPOS | esiste un ics tale che a implica [[bi]] | |
| BOA3021 | 1736-3 | `caldo` | `caldo` | VERB | controllare lemma e UPOS | dio po' che [[caldo]] | |
| BOA1006 | 197-0 | `cancello` | `cancello` | VERB | cancellare | [[cancello]] licia xxx e metto il suo nome | |
| TOD1002 | 873-1 | `che` | `che` | VERB | controllare lemma e UPOS | capite [[che]] razza che razza di attrezzature ha questa | |
| BOA3018 | 632-1 | `coming` | `coming` | VERB | controllare lemma e UPOS | fare [[coming]] out quindi dire la propria vera | |
| BOA3013 | 305-1 | `comparsa` | `comparsa` | VERB | comparire | è [[comparsa]] | |
| BOA3013 | 134-5 | `complicato` | `complicato` | VERB | complicare | poi eh è un po' [[complicato]] da spiegare | |
| BOA1015 | 290-5 | `computer` | `computer` | VERB | controllare lemma e UPOS | ce li ho già nel [[computer]] sì sì | |
| BOA1008 | 60-3 | `comunicato` | `comunicato` | VERB | comunicare | io ho già [[comunicato]] che | |
| TOA3010 | 455-9 | `concentrato` | `concentrato` | VERB | concentrare | cosa in più magari sei da solo [[concentrato]] | |
| TOD1005 | 964-3 | `concentrato` | `concentrato` | VERB | concentrare | che è (.) [[concentrato]] in una zona ben precisa | |
| BOA1001 | 32-15 | `controllato` | `controllato` | VERB | controllare | glielo dice lo segnala perché io ho [[controllato]] per vedere se c' erano già degli | |
| BOD1004 | 475-12 | `distrofica` | `distrofico` | VERB | controllare lemma e UPOS | la microglia invecchia e diventa senescente e [[distrofica]] la microglia non sarebbe più in grado | |
| BOA1006 | 114-5 | `documento` | `documento` | VERB | documentare | quindi sì pos~ mh mi [[documento]] e | |
| BOD1003 | 268-1 | `effe` | `effe` | VERB | controllare lemma e UPOS | non [[effe]] | |
| TOD1005 | 323-0 | `egiziano` | `egiziano` | VERB | controllare lemma e UPOS | [[egiziano]] | |
| TOD1002 | 1609-0 | `espliciti` | `esplicito` | VERB | esplicitare | [[espliciti]] | |
| TOA3008 | 1863-15 | `fortunato` | `fortunato` | VERB | controllare lemma e UPOS | deve cioè ogni giorno eh se sei [[fortunato]] insomma | |
| TOA3008 | 1864-3 | `fortunato` | `fortunato` | VERB | controllare lemma e UPOS | eh se sei [[fortunato]] | |
| BOA3018 | 369-4 | `già` | `già` | VERB | controllare lemma e UPOS | vabbè ma io avevo [[già]] pensato a tutto non ti preoccupare | |
| KPN014 | 119-2 | `grosse` | `grosso` | VERB | controllare lemma e UPOS | sì sono [[grosse]] tipo così o un po' meno | |
| BOA3001 | 1705-2 | `guadagnato` | `guadagnato` | VERB | guadagnare | ci avrebbe [[guadagnato]] di più comunque | |
| TOD1002 | 602-1 | `illimitato` | `illimitato` | VERB | controllare lemma e UPOS | quasi [[illimitato]] come il pubblico della televisione | |
| TOD1002 | 629-3 | `illimitato` | `illimitato` | VERB | controllare lemma e UPOS | un pubblico potenzialmente [[illimitato]] la radio | |
| BOA3021 | 1089-5 | `imagine` | `imagine` | VERB | controllare lemma e UPOS | e gli hanno fatto cantare [[imagine]] (.) di john lennon | |
| TOD1005bis | 980-1 | `incerta` | `incerto` | VERB | controllare lemma e UPOS | è [[incerta]] | |
| BOD1003 | 223-3 | `infinite` | `infinito` | VERB | controllare lemma e UPOS | immagino che siano [[infinite]] tesserine vediam se la matematica mi aiuta | |
| TOD1008 | 694-9 | `letterati` | `letterato` | VERB | controllare lemma e UPOS | saprà compiere una lettura ponderata dei testi [[letterati]] eccetera | |
| BOA3015 | 115-7 | `molte` | `molto` | VERB | controllare lemma e UPOS | ma è stata molto utile perché avrei [[molte]] critiche da da fare | |
| BOA1025 | 74-11 | `mostro` | `mostro` | VERB | mostrare | se trovo (.) esempi va bene lo [[mostro]] ma penso che in quello | |
| TOA1006 | 452-5 | `ospedaliere` | `ospedaliero` | VERB | controllare lemma e UPOS | delle malattie quelle indigene quelle [[ospedaliere]] me lo dice lei e io le | |
| TOD1016 | 985-7 | `ottava` | `ottavo` | VERB | controllare lemma e UPOS | sulla sesta ma poi ancora settima e [[ottava]] | |
| PBC007 | 645-2 | `passare,` | `passare,` | VERB | controllare lemma e UPOS | un lasciapassare [[passare,]] un nullaosta osta di | |
| BOD1003 | 467-3 | `perché` | `perché` | VERB | controllare lemma e UPOS | si ferma semplicemente [[perché]] siamo arrivati a zero quattro nove nove | |
| BOA3001 | 1108-9 | `pirati` | `pirato` | VERB | controllare lemma e UPOS | cosa io (.) anche in ehm (.) [[pirati]] dei caraibi | |
| TOD1005bis | 144-1 | `posto` | `posto` | VERB | porre, postare | allora [[posto]] che un sacco di dialetti non hanno | |
| BOA3001 | 992-9 | `preferita` | `preferito` | VERB | preferire | un sacco (.) sai la mia scena [[preferita]] qual è | |
| BOD2018 | 48-7 | `preferita` | `preferito` | VERB | preferire | okay e qual è la tua stanza [[preferita]] nella tua casa | |
| BOD2018 | 49-3 | `preferita` | `preferito` | VERB | preferire | la mia stanza [[preferita]] ah in realtà una volta era il | |
| BOA3001 | 1448-3 | `preferito` | `preferito` | VERB | preferire | è il film [[preferito]] dal mio ragazzo non so perché gli | |
| BOA3001 | 1465-3 | `preferito` | `preferito` | VERB | preferire | il suo film [[preferito]] in assoluto che avrà rivisto centomila volte | |
| BOA1006 | 128-5 | `progetti` | `progetto` | VERB | progettare | della se ci sono stati [[progetti]] presso le scuole a partire da questa | |
| BOA3004 | 1416-2 | `prostituti` | `prostituto` | VERB | controllare lemma e UPOS | sui bambini [[prostituti]] però (.) che è un argomento che | |
| BOA1001 | 575-4 | `quesiti` | `quesito` | VERB | controllare lemma e UPOS | soprattutto tenendo conto che [[quesiti]] vanno assemblati per aree | |
| TOD1005bis | 325-1a | `raccontar` | `raccontar` | VERB | raccontare | per [[raccontarvela]] | |
| BOD1011 | 1390-4 | `ragazzi` | `ragazzo` | VERB | controllare lemma e UPOS | è questa la differenza [[ragazzi]] | |
| TOA3010 | 361-7 | `ricorrente` | `ricorrente` | VERB | ricorrere | però un sogno che facevo a volte [[ricorrente]] era io che guidavo | |
| BOD2018 | 176-3a | `ritagliar` | `ritagliar` | VERB | ritagliare | e se volevo [[ritagliarmi]] anche dei momenti miei non facevo difficoltà | |
| TOD1002 | 1766-1 | `sciocchezze` | `sciocchezze` | VERB | controllare lemma e UPOS | sono [[sciocchezze]] il punto è | |
| BOA3021 | 1022-28 | `spinto` | `spinto` | VERB | spingere | lo tocca come a dire mi ha [[spinto]] lui x tipo | |
| BOD2009 | 2-7 | `spostato` | `spostato` | VERB | spostare | diec~ anni che vivevo lì mi sono [[spostato]] a cento metri più in là | |
| TOD1002 | 1765-5 | `stampato` | `stampato` | VERB | stampare | è più vecchio del testo [[stampato]] in bastoncini | |
| BOD1001 | 323-4 | `stato` | `stato` | VERB | essere, stare | di certo c' era [[stato]] errori ((legge)) | |
| BOA3004 | 1160-0 | `stefania` | `Stefania` | VERB | controllare lemma e UPOS | [[stefania]] | |
| TOD1016 | 530-10 | `subito` | `subito` | VERB | subire | saputo che la sua bella era aveva [[subito]] un affronto sarebbe partito per lavare | |
| KPN014 | 306-6 | `tanto` | `tanto` | VERB | controllare lemma e UPOS | io in più con lui è [[tanto]] che non lo vedo non c' è | |
| TOA3010 | 335-1 | `vacca` | `vacca` | VERB | controllare lemma e UPOS | porca [[vacca]] | |
| BOA3004 | 52-1 | `vino` | `vino` | VERB | controllare lemma e UPOS | che [[vino]] | |
| KPN014 | 264-2 | `vino` | `vino` | VERB | controllare lemma e UPOS | e (.) [[vino]] bianco vino rosso c' era | |
| BOA3010 | 1100-0 | `win` | `win` | VERB | controllare lemma e UPOS | [[win]] | |
| BOD1005 | 357-0 | `zeta` | `zeta` | VERB | controllare lemma e UPOS | [[zeta]] bi | |

## 4. UPOS probabilmente sbagliato

Casi isolati rispetto all’uso normale della stessa forma, scelti a mano leggendo il contesto.

| Conversazione | token_id | Forma | Lemma | UPOS | Proposta | Contesto | Correzione |
|---|---|---|---|---|---|---|---|
| BOD1005 | 288-4 | `ad` | `ad` | NOUN | ADP | ed è l' unico [[ad]] essere re di francia | |
| BOC1005 | 418-7 | `altri` | `altri` | CCONJ | DET o PRON | perché sono perché sono a~ allego anche [[altri]] materiali e quindi sì è sempre bene | |
| BOA3010 | 375-4 | `amore` | `amore` | ADJ | NOUN | eh cioè gli danno [[amore]] li coccolano eccetera eccetera però comunque sei | |
| KPN014 | 628-5 | `appunto` | `appuntare` | VERB | ADV | eh no quello grosso (.) [[appunto]] ti stavo dicendo che era mio | |
| PBC007 | 546-3 | `appunto` | `appunto` | ADJ | ADV | era un paese [[appunto]] di Romagna meldola forlì | |
| BOC1005 | 237-8 | `base` | `base` | ADP | NOUN | ehm l' insegnamento (.) mh varia in [[base]] (.) all' età | |
| BOC1005 | 260-2 | `base` | `base` | ADV | NOUN | ehm in [[base]] a questa diciamo che l' insegnante può | |
| TOD1002 | 264-0 | `base` | `base` | ADJ | NOUN | [[base]] della comunicazione umana | |
| BOD2009 | 215-3 | `beh` | `beh` | ADJ | INTJ | l' avete compra~ [[beh]] ci sta anche noi abbiamo fatto così | |
| TOA3008 | 181-2 | `beh` | `beh` | ADJ | INTJ | ah mh [[beh]] | |
| BOA3004 | 727-1 | `bello` | `bello` | PRON | ADJ | che [[bello]] non dover più partire per pisa | |
| KPC004 | 161-7 | `boh` | `boh` | ADJ | INTJ | beh ci sta come film d' amore [[boh]] (.) non vedo niente di di x | |
| TOA3006 | 101-10 | `boh` | `boh` | ADJ | INTJ | media avevo di media avevo ventisette (.) [[boh]] punto sette | |
| TOA3006 | 187-7 | `boh` | `boh` | ADV | INTJ | e poi sono anche cose che dici [[boh]] cioè io pago settemila ottomila euro per | |
| TOA3006 | 293-2 | `boh` | `boh` | ADV | INTJ | ma io [[boh]] capito io l' ho semp~ x con | |
| BOD1005 | 903-1 | `che` | `che` | NOUN | SCONJ o PRON | tale [[che]] | |
| BOD1005 | 910-1 | `che` | `che` | NOUN | SCONJ o PRON | tale [[che]] qu di ipsilon o erre di ics | |
| BOA3021 | 962-7 | `comunque` | `comunque` | DET | ADV | se arrivi in serie ci guarda che [[comunque]] tipo gli anni che fai se rimani | |
| BOA3017 | 1060-0 | `cos'` | `cosa` | ADV | PRON | [[cos']] è che ha detto scusa | |
| BOA3017 | 1148-1 | `cos'` | `cosa` | ADV | PRON | che [[cos']] è salato | |
| BOC1005 | 134-4 | `cosa` | `cosa` | DET | PRON o DET interrogativo: controllare | questa oggettività da che [[cosa]] può essere invece (.) rinforzata | |
| BOD1011 | 948-25a | `d'` | `di` | NOUN | ADP | quello è il punto di vista etico [[d']] accordo | |
| BOD1011 | 1562-8a | `d'` | `di` | PRON | ADP | fanno l' emme gi effe tutti sono [[d']] accordo con l' emme gi effe io | |
| BOD2009 | 474-4 | `e` | `e` | NOUN | CCONJ, salvo il nome della lettera | eh non niente dai [[e]] lui | |
| TOD1005bis | 52-3 | `e` | `e` | NOUN | CCONJ, salvo il nome della lettera | non posso scrivere [[e]] | |
| BOA3017 | 1056-2 | `era` | `essere` | INTJ | AUX o VERB | no (.) [[era]] | |
| PBC007 | 1264-3 | `era` | `era` | ADV | AUX o VERB | quindi c' è [[era]] come un villaggio | |
| BOD1005 | 317-5 | `esempio` | `esempio` | ADJ | NOUN | i~ aggiungere altri operatori ad [[esempio]] operatore iota | |
| BOA3015 | 289-1 | `faccio` | `faccio` | NOUN | VERB | gli [[faccio]] oddio ma è di è di fronte | |
| TOA3008 | 1644-21 | `genere` | `genere` | VERB | NOUN | su facebook la dice lunga su che [[genere]] (.) cioè non per (.) bistrattare facebook | |
| BOD2009 | 218-8 | `guarda` | `guarda` | NOUN | VERB | che cosa vogliam farne io ho detto [[guarda]] | |
| TOA3006 | 300-14 | `guarda` | `guarda` | NOUN | VERB | dice il tizio su internet sicuro entro [[guarda]] | |
| TOD1005 | 264-8 | `guarda` | `guardo` | ADJ | VERB o INTJ | ti prende per mano e ti dice [[guarda]] | |
| BOC1008 | 137-12 | `ho` | `ho` | ADJ | AUX o VERB | per esempio essevio oppure nei costrutti presentativi [[ho]] ics che c' è ics che | |
| TOA3008 | 1401-1 | `la` | `là` | ADV | forma là? | mettiamoci [[la]] perché qua è siamo troppo vicini al | |
| TOA3008 | 1493-2 | `libro` | `libro` | ADP | NOUN | come oggetto [[libro]] (.) i due che ho visto da | |
| PTA002 | 12-1 | `lingue` | `lingue` | NUM | NOUN | che [[lingue]] conosci | |
| PTA002 | 14-1 | `lingue` | `lingue` | NUM | NOUN | che [[lingue]] conosci | |
| BOD2009 | 163-14 | `magari` | `magari` | ADJ | ADV | la prima vol~ cioè le altre volte [[magari]] dormivo via però | |
| BOD2009 | 133-5 | `mamma` | `mamma` | ADJ | NOUN | mia anche mia mamma mia [[mamma]] luce e televisione | |
| BOD1011 | 818-14 | `matrimonio` | `matrimonio` | ADJ | NOUN | di vista giuridico tra matrimonio combinato e [[matrimonio]] forzato perché quello forzato uno dei due | |
| BOA3004 | 1328-13 | `mondo` | `mondo` | ADJ | NOUN | pagina e venti minuti di radio tre [[mondo]] | |
| BOD2009 | 87-2 | `musica` | `musica` | ADJ | NOUN | ma almeno [[musica]] bella | |
| TOA3006 | 64-8 | `musica` | `musicare` | VERB | NOUN | vero però come faccio cioè allora io [[musica]] eh per prendere eh più a parte | |
| TOA3006 | 69-2 | `musica` | `musica` | ADJ | NOUN | no poi [[musica]] cioè nel senso scherziamo ventitré era un | |
| BOA3017 | 937-17 | `ne` | `in` | ADP | PRON o in+il: controllare | tutto compreso il dildo che c' aveva [[ne]] il ((ride)) | |
| KPC003 | 180-9 | `ne` | `ne` | CCONJ | CCONJ con lemma né | è un capello corto non può essere [[ne]] mio ne tuo (.) perché dovrebbe essere | |
| KPC003 | 180-11 | `ne` | `ne` | CCONJ | CCONJ con lemma né | capello corto non può essere ne mio [[ne]] tuo (.) perché dovrebbe essere mio | |
| BOA3004 | 1446-3 | `non` | `non` | NOUN | ADV | non vede altro [[non]] è che xx | |
| BOA3018 | 230-0 | `non` | `non` | INTJ | ADV | [[non]] so se ci fosse prima non sono | |
| PBB004 | 707-3 | `o` | `o` | INTJ | CCONJ | perché son chiusi [[o]] son chiusi i manicomi | |
| BOA3013 | 122-11 | `penso` | `penso` | NOUN | VERB | è il nostro o quello di agrigento [[penso]] sia il nostro | |
| TOA3006 | 176-14 | `penso` | `penso` | NOUN | VERB | dicono (.) arrivederci perché comunque sono tipo [[penso]] che ne prendano (.) ma eh allora | |
| TOD1016 | 986-0 | `perché` | `perché` | ADJ | SCONJ o ADV | [[perché]] in realtà | |
| TOD1008 | 456-1 | `petrarca` | `Petrarca` | ADV | PROPN | eh [[petrarca]] aveva ricevuto la laurea | |
| TOD1008 | 1039-0 | `petrarca` | `Petrarca` | ADV | PROPN | [[petrarca]] di enrico fenzi vedete | |
| BOD1011 | 679-3 | `più` | `più` | ADP | ADV | chi può produrre [[più]] informazioni più più dati | |
| BOD1003 | 938-0 | `primo` | `primo` | ADP | ADJ o ADV | [[primo]] perché non muore nessuno (.) secondo perché | |
| BOA1005 | 75-15 | `punto` | `puntare` | VERB | NOUN, salvo il verbo puntare | è un' enorme biblioteca quindi io lì [[punto]] a raccogliere tantissimo materiale | |
| BOD1011 | 1003-3 | `punto` | `punto` | PRON | NOUN | prima di tutto [[punto]] di vista emico | |
| BOA3021 | 1303-6 | `puoi` | `puo` | DET | AUX | poi (.) è anche vero che [[puoi]] s~ cioè (.) in realtà cioè nel | |
| PBC007 | 383-3 | `quel` | `quello` | ADJ | DET | da da da [[quel]] periodo al periodo medievale | |
| PBC007 | 521-6 | `quel` | `quello` | ADJ | DET | i bambini d' elementari per scrivere [[quel]] nome proprio con le loro mani | |
| BOA1017 | 6-1 | `quella` | `quello` | ADJ | DET | ah [[quella]] mail | |
| PBC007 | 671-1 | `quella` | `quello` | ADJ | DET | che [[quella]] villetta è stata rasa al suolo | |
| BOA1010 | 64-5 | `quelle` | `quello` | ADJ | DET | mh cioè è solo per [[quelle]] discipline lì | |
| PBC007 | 519-1 | `quelle` | `quello` | ADJ | DET | con [[quelle]] pietre | |
| BOA1017 | 18-8 | `quest'` | `questo` | ADJ | DET | se vanno bene tutti gli esami di [[quest']] anno giugno luglio | |
| PBB004 | 243-3 | `sai` | `sai` | ADV | VERB | non lo so [[sai]] i giovani io coi giovani non ho | |
| TOA3006 | 224-53 | `sai` | `sai` | ADV | VERB | tutte le serie che non ho guardato [[sai]] faccio un po' di no | |
| BOA3017 | 691-0 | `so` | `sapere` | ADV | VERB | [[so]] che la proclamazione è alle due fino | |
| BOA3010 | 397-14 | `sono` | `essere` | CCONJ | AUX o VERB | questi sono razzisti da fare schifo però [[sono]] anche gentili io non capisco | |
| BOA3021 | 1533-15 | `tipo` | `tipo` | SCONJ | NOUN o ADV | (.) perché di solito la gente legge [[tipo]] le prime tre quattro lettere x | |
| TOA3006 | 79-9 | `tipo` | `tipo` | DET | NOUN o ADV | poi mi dà fastidio perché io ho [[tipo]] tipo sei sette trenta di cui tipo | |
| BOA3004 | 1719-2 | `tu` | `tu` | ADP | PRON | è vero [[tu]] il kebab spesso lo lasci | |
| TOA3006 | 293-38 | `vado` | `vado` | NOUN | VERB | tornare cioè io non vorrei mai dire [[vado]] e non torno più | |
| BOA3021 | 2040-9 | `vai` | `vai` | NOUN | VERB | e ipo vuol dire che ingrassi iper [[vai]] troppo veloce e quindi dimagrisci | |
| BOD2018 | 71-10 | `vai` | `andare` | NOUN | VERB | niente in quella zona quindi per forza [[vai]] in centro | |
| TOA3006 | 287-27 | `vai` | `vai` | ADV | VERB | tanto rispetto ad altri posti perché minchia [[vai]] una settimana mi spenno tutto quello che | |
| BOA3021 | 730-2 | `voglio` | `voglio` | NOUN | VERB o AUX | eh dai [[voglio]] dire gli devi | |
| BOA3010 | 836-8 | `volevo` | `volevo` | NOUN | VERB o AUX | mi piaceva il caffè e siccome lo [[volevo]] | |

## 5. Forma completata rispetto allo span

La convenzione indicata è che `form` conserva la forma pronunciata. La proposta riporta la forma dello span. Alcuni casi possono essere refusi dello span, da lasciare.

| Conversazione | token_id | Forma | Lemma | UPOS | Proposta | Contesto | Correzione |
|---|---|---|---|---|---|---|---|
| BOD2007 | 400-4 | `abbiamo` | `avere` | AUX | forma: abbiam | in estate sì infatti [[abbiamo]] fatto l' ultima cena lì (.) per | |
| BOD2007 | 418-9 | `abbiamo` | `avere` | AUX | forma: abbiam | in una casa (.) un airbnb (.) [[abbiamo]] fatto una settimana (.) e poi (.) | |
| BOD2007 | 500-13 | `abbiamo` | `avere` | AUX | forma: abbiam | anche alla cena~ l' ultima cena che [[abbiamo]] fatto è stata molto bella | |
| BOA3017 | 902-0 | `a~` | `x` | X | forma: a | [[a~]] doppia parentesi testa di cazzo ((ride)) | |
| PBC007 | 432-2 | `cosa` | `cosa` | PRON | forma: cos' | e quindi [[cosa]] era nell' ottocento questo quartiere cosa è | |
| TOD1016 | 589-10 | `dell'` | `di+il` | ADP+DET | forma: dell | è questa idea del non avere tempo [[dell']] dell' andar di fretta | |
| BOA3017 | 668-0 | `eh` | `eh` | INTJ | forma: e | [[eh]] sì | |
| PBC007 | 575-6 | `erano` | `essere` | AUX | forma: eran | da da da fasciste sempre vestite [[erano]] tutte figlie di | |
| PBB004 | 765-5 | `hai` | `avere` | AUX | forma: ha | però tu bologn~ tu gina [[hai]] detto subito sì | |
| BOA3017 | 1057-2 | `la` | `la` | PRON | forma: l | una cagata [[la]] deve spara' sempre e comunque xxx | |
| BOD2009 | 245-7 | `la` | `la` | PRON | forma: l' | e quindi adesso (.) per una settimana [[la]] accendevan di notte | |
| BOA3017 | 487-1 | `mhmh` | `mhmh` | INTJ | forma: mh | [[mhmh]] | |
| TOD1005bis | 795-16 | `parlate` | `parlare` | VERB | forma: parlat | delle poche lingue semitiche che vengono ancora [[parlate]] (.) in numeri consistenti comunque | |
| TOD1016 | 1128-3 | `poi` | `poi` | ADV | forma: po | mo ((canta)) e [[poi]] so~ | |
| TOD1016 | 570-3 | `quest'` | `questo` | DET | forma: ques' | ha solo (.) [[quest']] aria qua | |
| TOD1005bis | 988-1 | `questa` | `questo` | PRON | forma: ques | di [[questa]] | |
| KPC004 | 724-28 | `queste` | `questo` | DET | forma: ste | so se hai presente che ci stanno [[queste]] stradine | |
| BOD2007 | 519-8 | `questi` | `questo` | PRON | forma: sti | mi manc~ dopo se riesco a dare [[questi]] due qua a settembre dopo me ne | |
| KPC004 | 618-3 | `questi` | `questo` | DET | forma: sti | vediamo se troviamo [[questi]] due libri | |
| KPC004 | 678-6 | `questo` | `questo` | DET | forma: sto | di solito no però voleva solo [[questo]] costume intero | |
| TOD1016 | 467-5 | `scelta` | `scelta` | NOUN | forma: scelt | qualità del verso per la [[scelta]] delle rime delle parole eccetera | |
| BOD2009 | 30-20 | `sessanta` | `sessanta` | NUM | forma: sessant' | euro per fare la festa dei suoi [[sessanta]] anni | |
| BOD2007 | 490-3 | `siamo` | `essere` | AUX | forma: siam | la mattina ci [[siamo]] messi subito lì e la spiaggia era | |
| BOD2009 | 5-1 | `siamo` | `essere` | AUX | forma: siam | ci [[siamo]] spostati lì solo che dai è stato | |
| BOD2009 | 12-9 | `siamo` | `essere` | AUX | forma: siam | di spazio una zona tranquilla dove ci [[siamo]] sempre trovati da dio (.) alla fine | |
| BOD2009 | 55-4 | `siamo` | `essere` | AUX | forma: siam | poi dopo noi ci [[siamo]] spostati adesso ci abitiamo solo noi nella | |
| PBC007 | 683-0 | `siccome` | `siccome` | ADV | forma: siccom | [[siccome]] il mio è un vecchio convento | |
| BOD2007 | 404-13 | `sono` | `essere` | AUX | forma: son | sono l' unico maschio tutte le altre [[sono]] donne però l' unico maschio x ((ride)) | |
| BOD2007 | 422-1 | `sono` | `essere` | AUX | forma: son | ci [[sono]] stati episodi strani | |
| BOD2007 | 441-13 | `sono` | `essere` | AUX | forma: son | cioè più o meno i gusti sono [[sono]] gli stessi per tutti diciamo | |
| BOD2007 | 499-1 | `sono` | `essere` | AUX | forma: son | ci [[sono]] stati altri momenti belli (.) mh (.) | |
| BOD2007 | 526-1 | `sono` | `essere` | AUX | forma: son | perché [[sono]] partito subito a novembre | |
| BOD2007 | 533-6 | `sono` | `essere` | AUX | forma: son | corri vicino a casa oppure ci [[sono]] dei posti | |
| BOD2007 | 540-0 | `sono` | `essere` | AUX | forma: son | [[sono]] solo case di campagna sai quelle per | |
| BOD2009 | 58-0 | `sono` | `essere` | AUX | forma: son | [[sono]] di @nomeluogo come tutta la mia famiglia | |
| BOD2009 | 568-3 | `sono` | `essere` | AUX | forma: son | beh è giusto [[sono]] brutte però eh | |
| PBC007 | 9-1 | `sono` | `essere` | VERB | forma: son | benissimo [[sono]] cinquant' anni che abi~ sessant' anni | |
| BOD2007 | 310-10 | `stanno` | `stare` | AUX | forma: stan | comunque è la periferia adesso insomma (.) [[stanno]] nascendo delle case in periferia che son | |
| PBB004 | 890-8 | `teleno~` | `teleno~` | VERB | forma: teleno | molto queste queste cose qui poi le [[teleno~]] le telenovelas | |
| BOA3017 | 892-10 | `ti` | `ti` | NOUN | forma: t | mi mi vuoi chiamare troia con la [[ti]] maiuscola non lo posso censurare | |
| BOD2009 | 200-10 | `trentuno` | `trentuno` | NUM | forma: trentun' | sappia~ ah ciò quello grande c' ha [[trentuno]] anni | |
| TOD1005bis | 722-2 | `una` | `uno` | DET | forma: un | ci sono [[una]] serie di parole è una delle radici | |
| PBB004 | 143-1 | `vabbè` | `vabbè` | INTJ | forma: va | beh [[vabbè]] oh (.) punti di vista io non | |

## 6. Punteggiatura rimasta in form o lemma

| Conversazione | token_id | Forma | Lemma | UPOS | Proposta | Contesto | Correzione |
|---|---|---|---|---|---|---|---|
| BOD2005 | 589-1 | `arancioni,,` | `arancione` | ADJ | togliere la punteggiatura | sono [[arancioni,,]] | |
| TOA3008 | 1281-0 | `bourdieu..` | `Bourdieu` | PROPN | togliere la punteggiatura | [[bourdieu..]] | |
| BOD2005 | 642-0 | `capi?'` | `capire` | VERB | togliere la punteggiatura | [[capi?']] | |
| BOD1011 | 1448-2 | `culturali,` | `culturale` | ADJ | togliere la punteggiatura | sono pratiche [[culturali,]] di determinati popoli | |
| BOD2007 | 489-7 | `era::` | `essere` | AUX | togliere la punteggiatura | cioè siamo arrivati lì che la spiaggia [[era::]] cioè non c' era ancora troppa gente | |
| BOD2005 | 282-15 | `faccia,,` | `faccia` | NOUN | togliere la punteggiatura | senza manco senza manco il sorriso in [[faccia,,]] | |
| BOD2005 | 99-0 | `mado':` | `Madonna` | PROPN | togliere la punteggiatura | [[mado':]] per me era bellissimo | |
| KPC001 | 536-12 | `mado'::` | `Madonna` | PROPN | togliere la punteggiatura | l' ha passato okay (.) ma venerdì [[mado'::]] | |
| TOA3008 | 1998-0 | `papà.,` | `papà` | NOUN | togliere la punteggiatura | [[papà.,]] | |
| TOD1002 | 811-18 | `ro:ck,,` | `rock` | NOUN | togliere la punteggiatura | è un professore che parla di di [[ro:ck,,]] | |
| TOA3008 | 1315-1 | `saint-exupéry.` | `Saint-Exupéry` | PROPN | togliere la punteggiatura | de [[saint-exupéry.]] | |
| TOA3008 | 1313-1 | `saint~exupéry.` | `Saint-Exupéry` | PROPN | togliere la punteggiatura | de [[saint~exupéry.]] | |
| TOD1005 | 1299-2 | `un.,` | `uno` | DET | togliere la punteggiatura | facciamo (.) [[un.,]] | |

## 7. Forma e span diversi per altre ragioni

Molti sono refusi della trascrizione corretti in `form` (va bene). Da controllare quelli in cui le due parole sono diverse: potrebbero essere errori di allineamento.

| Conversazione | token_id | Forma | Lemma | UPOS | Proposta | Contesto | Correzione |
|---|---|---|---|---|---|---|---|
| PBB004 | 248-0 | `a` | `a` | INTJ | span: al | [[a]] mh | |
| TOD1016 | 1293-3 | `accompagnamento` | `accompagnamento` | NOUN | span: accompagnamente | viene espresso dall' [[accompagnamento]] e lui invece canta | |
| PBB004 | 285-8 | `ai` | `a+il` | ADP+DET | span: i | vi ricordate che vi è accaduta legata [[ai]] portici | |
| TOA3010 | 433-1 | `al` | `aldilà` | ADV | span: aldilà | comunque [[al]] dell' esito che avrà questo incontro | |
| TOD1005bis | 436-7 | `albicocche` | `albicocca` | NOUN | span: albibocche | sì dillo ta~ al massimo se dici [[albicocche]] dico no albicocche no | |
| TOD1016 | 757-1 | `alcun` | `alcuno` | DET | span: alun | senza [[alcun]] ordine d~ la danza sia ((legge)) | |
| TOD1016 | 1324-15 | `altra` | `altro` | ADJ | span: alra | quinto ma non può andare fino dall' [[altra]] parte | |
| TOD1016 | 571-17 | `altri` | `altro` | ADJ | span: altir | di (.) voi qua vadano e gli [[altri]] vadan là ma | |
| TOD1005bis | 294-2 | `amorreo` | `amorreo` | NOUN | span: =amo | con l' [[amorreo]] che è un' altra lingua semitica estinta | |
| TOD1005bis | 1146-11 | `andati` | `andare` | VERB | span: andata | più sassi su cui scrivere e sono [[andati]] al sud | |
| TOD1016 | 748-15 | `andati` | `andare` | VERB | span: andarti | quella cerca menar e fin qua siamo [[andati]] di seguito ((legge)) | |
| TOD1005bis | 831-4 | `archeologi` | `archeologo` | NOUN | span: archeologici | e per comodità gli [[archeologi]] hanno detto vabbé t~ tutto quello che | |
| TOD1016 | 1000-8 | `arriviamo` | `arrivare` | VERB | span: arrivaimo | sua pace la mia dipende vedete che [[arriviamo]] a dieci | |
| BOA3017 | 687-1 | `assai` | `assai` | ADV | span: sai | ma [[assai]] stiamo a casa per cena | |
| TOD1005bis | 336-3 | `calendario` | `calendario` | NOUN | span: caledario | dopo cristo nel [[calendario]] | |
| BOA3017 | 798-4 | `ce` | `ci` | PRON | span: (ci) | ah direi che c~ [[ce]] stamo pure a trattene' troppo secondo me | |
| KPC003 | 422-6 | `chicchi` | `chicco` | NOUN | span: chicci | mi si sono staccati tutti i [[chicchi]] (.) dell' uva | |
| TOD1016 | 1411-10 | `chiederò` | `chiedere` | VERB | span: chioederò | non sono programma d' esame non vi [[chiederò]] mai né il totale cromatico né un' | |
| BOA3017 | 642-3 | `ci` | `ci` | PRON | span: ti | non è che [[ci]] tengo più di tanto | |
| PBB004 | 678-2 | `cinquant'` | `cinquanta` | NOUN | span: cinquantanni | dopo i [[cinquant']] anni non è più possibile farlo | |
| PBB004 | 741-6 | `cinquant'` | `cinquanta` | NUM | span: cinquantanni | no no basta (.) dopo i [[cinquant']] anni bisogna stare a casa | |
| KPN014 | 376-5 | `circa` | `circa` | NOUN | span: circia | con ottanta fino a uno [[circa]] | |
| BOD2007 | 142-2b | `come` | `come` | ADV | span: ~come | e tu come [[come]] ti muovi per @nomepaese? | |
| TOD1016 | 780-5 | `completare` | `completare` | VERB | span: ocompletare | che mi danno modo di [[completare]] la melodia | |
| BOA3017 | 766-6 | `co~` | `x` | X | span: (c[osa) | celiaci eh ma oh eh oh [[co~]] fai | |
| BOA3017 | 798-3 | `c~` | `x` | X | span: ci)] | ah direi che [[c~]] ce stamo pure a trattene' troppo secondo | |
| BOA3017 | 647-10 | `de` | `di` | ADP | span: (di) | cosa più bella del mondo l' ovo [[de]] pasqua | |
| BOA3017 | 759-7 | `de` | `di` | ADP | span: (di) | non si capi~ ma non è pari [[de]] cervello cioè | |
| BOD2018 | 194-12 | `de` | `di` | ADP | span: da | però era proprio l' esigenza de sta [[de]] sola in dei momenti | |
| BOD2018 | 23-13 | `delle` | `del` | DET | span: dalle | io non lo so ma ho visto [[delle]] foto | |
| TOD1016 | 761-14 | `devi` | `dovere` | AUX | span: d:vi | decina devi aumentar devi aumentar devi aumentar [[devi]] (.) devi aumentar ((legge)) | |
| TOD1005bis | 797-7 | `discendente` | `discendente` | NOUN | span: discen | nel nel suo alfabeto che è un [[discendente]] antico discendente discendente di di di questo | |
| TOD1016 | 1380-2 | `dodici` | `dodici` | NUM | span: didici | usa questi [[dodici]] suoni (.) alla pari (.) tutti insieme | |
| PBB004 | 848-3 | `e` | `e` | CCONJ | span: è:]: | perché eri piccoli~ [[e]] in famiglia no | |
| PBB004 | 528-3 | `eh` | `eh` | INTJ | span: °vabbè°] | sì sì sì [[eh]] eh ((borbotta)) | |
| TOD1005bis | 364-0 | `eh` | `eh` | INTJ | span: he | [[eh]] queste tre fasi in | |
| BOC1001 | 36-0 | `ehm` | `ehm` | INTJ | span: e::hm::e | [[ehm]] così po~ poté riprendere la sua attività | |
| TOD1016 | 1027-5 | `esempio` | `esempio` | NOUN | span: esemio | questa qua è proprio l' [[esempio]] di un' aria | |
| BOA3017 | 773-2 | `esse` | `essere` | AUX | span: (e]ssere) | cioè deve [[esse]] un' intolleranza | |
| BOA3017 | 774-5 | `esse` | `essere` | AUX | span: (essere) | abbastanz~ cioè la percentuale deve [[esse]] alta | |
| TOD1016 | 1353-13 | `fate` | `fare` | VERB | span: fare | le scale cromatiche sono quelle dove voi [[fate]] tutti | |
| TOD1005bis | 762-0 | `glielo` | `gli+lo` | PRON+PRON | span: li | [[glielo]] compravano i copti tutti gli compravano st' | |
| BOD2007 | 17-3 | `grande` | `grande` | ADJ | span: grande::[o:] | è una casa [[grande]] | |
| PBB004 | 1086-1 | `i` | `il` | DET | span: di | finiti [[i]] giochi perché lei no in discoteca non | |
| TOD1016 | 1402-5 | `imbrogliato` | `imbrogliare` | VERB | span: imbroglaito | mh non so se ho [[imbrogliato]] ancora di più le carte o mi | |
| TOD1005bis | 227-0 | `indoeuropeo` | `indoeuropeo` | NOUN | span: <i::ndo | [[indoeuropeo]] | |
| TOD1005bis | 240-8 | `indoeuropeo` | `indoeuropeo` | NOUN | span: indo | indietro indietro indietro proviamo a ricostruire questo [[indoeuropeo]] quindi la domanda è | |
| TOD1016 | 1050-5 | `instabile` | `instabile` | ADJ | span: istabile | quindi di una melodia continuamente [[instabile]] (.) eh | |
| TOD1016 | 1232-0 | `intellettuale` | `intellettuale` | ADJ | span: intelletutale | [[intellettuale]] | |
| BOA3021 | 296-12 | `intrasmissione` | `intrasmissione` | NOUN | span: trasmissione | gente la gente che chiamava benson in [[intrasmissione]] per dire | |
| TOD1016 | 1029-8 | `invece` | `invece` | ADV | span: inveche | subito dunque don ottavio è una voce [[invece]] più chiara | |
| BOA3017 | 620-0 | `io` | `io` | PRON | span: [perché | [[io]] ti ho detto che | |
| TOD1005bis | 994-12 | `iscrizione` | `iscrizione` | NOUN | span: iscri | slide di questa però c' è un' [[iscrizione]] che è stata trovata a wadi sirhan | |
| TOD1005bis | 829-3 | `iscrizioni` | `iscrizione` | NOUN | span: iscri | alcune di queste [[iscrizioni]] | |
| BOA3017 | 1077-8 | `lia` | `Lia` | PROPN | span: (lei) | quando lui piglia per il culo a [[lia]] e la fa incazzare è uguale | |
| TOD1005bis | 1012-2 | `lingua` | `lingua` | NOUN | span: ingua | in questa [[lingua]] safaitica che alcuni dicono non tutti ma | |
| TOD1005bis | 832-7 | `lo` | `il` | DET | span: le | di di quelli che sono oggi sono [[lo]] yemen e l' oman lo chiamiamo nordarabico | |
| BOA3017 | 977-7 | `magni` | `mangiare` | VERB | span: (mang[i::]) | tanto ti fa pure schifo perché lo [[magni]] | |
| BOA3017 | 623-13 | `manco` | `manco` | ADV | span: manzo | mangiato intero quello grosso gliel' ho portato [[manco]] un pezzetto me n' ha lasciato | |
| TOD1005bis | 233-7 | `metodo` | `metodo` | NOUN | span: meotodo | si applica quello che si chiama il [[metodo]] comparativo | |
| PBB004 | 988-12 | `mi` | `mi` | PRON | span: ho | son scappato via non ho fatto non [[mi]] han visto neanche | |
| TOD1016 | 418-7 | `millesettecentottantasei` | `millesettecentottantasei` | NUM | span: millesettecentottantEsei | la prima le nozze di figaro (.) [[millesettecentottantasei]] | |
| TOD1005bis | 516-11 | `napoletano` | `napoletano` | ADJ | span: napolentano | su un muro ah matteo è un [[napoletano]] | |
| TOD1005bis | 518-8 | `napoletano` | `napoletano` | ADJ | span: napolentano. | dicono ah qua c' era matteo il [[napoletano]] e invece no | |
| TOD1005bis | 936-0 | `negev` | `Negev` | PROPN | span: neghev | [[negev]] is~ deserto israeliano e nord dell' arabia | |
| TOD1005bis | 1141-0 | `nel` | `in+il` | ADP+DET | span: sel | [[nel]] setti~ sesto settimo secolo questi li troviamo | |
| TOD1005bis | 662-0 | `okay` | `ok` | INTJ | span: oaky, | [[okay]] | |
| BOA3017 | 647-9 | `ovo` | `uovo` | NOUN | span: (uovo) | la cosa più bella del mondo l' [[ovo]] de pasqua | |
| BOA3017 | 1042-2 | `parla` | `parlare` | VERB | span: parlan | è vero [[parla]] così | |
| BOC1005 | 389-16 | `passare` | `passare` | VERB | span: passi | i laboratori linguistici sono tuttora (.) quindi [[passare]] da una dimensione magari di lavoro più | |
| BOA3017 | 652-8 | `perfetto` | `perfetto` | ADJ | span: perfettp | bene siamo pari a p~ a posto [[perfetto]] | |
| TOD1016 | 1369-5 | `pianoforte` | `pianoforte` | NOUN | span: panofo::rte | quando l' accordatore prova il [[pianoforte]] o voi vi volete scaldare le dita | |
| TOD1005bis | 985-6 | `più` | `più` | ADV | span: pù | ma ce n' é una molto [[più]] vecchia che è stata trovata | |
| PBC007 | 432-11 | `poi` | `poi` | ADV | span: pai | nell' ottocento questo quartiere cosa è diventato [[poi]] | |
| BOA3017 | 691-3 | `proclamazione` | `proclamazione` | NOUN | span: programmazione | so che la [[proclamazione]] è alle due fino alle cinque sei | |
| BOA3017 | 694-7 | `proclamazione` | `proclamazione` | NOUN | span: programmazione | lei ha detto che c' ha la [[proclamazione]] alle quattro | |
| TOD1016 | 908-12 | `psicologia` | `psicologia` | NOUN | span: psicologie | a un caso particolare proprio legato alla [[psicologia]] di questo | |
| BOD2018 | 81-9 | `quaranta` | `quaranta` | NUM | span: quaranti | ne sono pochi e passano tipo ogni [[quaranta]] minuti ogni mezz' ora così quindi in | |
| TOD1005bis | 680-1 | `ricchi` | `ricco` | ADJ | span: ricchì | così [[ricchi]] benestanti quando i romani arrivano | |
| TOD1005bis | 11-3 | `richiederebbe` | `richiedere` | VERB | span: richierebbe | ovviamente questo non [[richiederebbe]] un lavoro (.) infinito | |
| BOD2009 | 288-16 | `risentono` | `risentire` | VERB | span: risentono°[é | se ne fregano non è che si [[risentono]] come se non dicessi nien~ | |
| TOD1005bis | 945-8 | `safaitico` | `safaitico` | NOUN | span: <safaritico>, | è una lingua che hanno chiamato safa~ [[safaitico]] | |
| TOD1016 | 901-13 | `scivolamento` | `scivolamento` | NOUN | span: scivolamente | ma vi voglio solo far sentire quello [[scivolamento]] sono pochi secondi | |
| TOD1016 | 426-4 | `scriverà` | `scrivere` | VERB | span: scirverà | e un' altra ne [[scriverà]] dopo | |
| BOD2007 | 325-8b | `se` | `se` | SCONJ | span: ~se | chiaro che insomma (.) se devo stare [[se]] devo partire il freddo in inverno magari | |
| TOD1005bis | 333-2 | `seicentodieci` | `seicentodieci` | NUM | span: seicento, | prima sura [[seicentodieci]] | |
| TOD1005bis | 1110-2 | `sembra` | `sembrare` | VERB | span: semra | che abbiamo [[sembra]] che parlassero una lingua | |
| TOD1016 | 656-10 | `sempre` | `sempre` | ADV | span: smepre | naturalmente voce di basso quindi c' è [[sempre]] quella | |
| TOD1016 | 1251-3 | `sempre` | `sempre` | ADV | span: semrpe.° | lo lo ripeto [[sempre]] | |
| TOD1005bis | 722-3 | `serie` | `serie` | NOUN | span: sarei | ci sono una [[serie]] di parole è una delle radici per | |
| TOD1016 | 877-7 | `si` | `si` | PRON | span: di | e don giovanni è uno che quando [[si]] mette in testa un' idea non molla | |
| TOD1016 | 719-4 | `simultaneamente` | `simultaneamente` | ADV | span: simultaneamenrte | e le fa suonare [[simultaneamente]] proprio come si usava | |
| BOD1005 | 942-1 | `sostituire` | `sostituire` | VERB | span: sostituite | semplicemente [[sostituire]] | |
| TOD1016 | 727-2 | `sovrapposizione` | `sovrapposizione` | NOUN | span: spvrapposizione | quella tipica [[sovrapposizione]] anche acustica che mozart | |
| BOA3017 | 798-5 | `stamo` | `stare` | VERB | span: (stiamo) | ah direi che c~ ce [[stamo]] pure a trattene' troppo secondo me | |
| TOD1016 | 657-9 | `stravolgevo` | `stravolgere` | VERB | span: stavolgevo | connotazione che io adesso vi s~ vi [[stravolgevo]] lie~ lievemente ma comunque rimane identico alla | |
| BOD2007 | 22-0 | `sì` | `sì` | ADV | span: [si:: | [[sì]] mh diciamo intorno agli ottanta metri quadrati | |
| BOD2018 | 37-0 | `sì` | `sì` | ADV | span: si. | [[sì]] cioè diciamo che io ho sempre vissuto | |
| BOD2018 | 75-20 | `sì` | `sì` | ADV | span: si | la bici o cioè andare a piedi [[sì]] ma durante il giorno è possibile perché | |
| BOD2018 | 138-18 | `sì` | `sì` | ADV | span: si | via irnerio zona irnerio così sono più [[sì]] anni cinquanta credo | |
| BOD2018 | 149-0 | `sì` | `sì` | ADV | span: si. | [[sì]] | |
| BOD2018 | 179-0 | `sì` | `sì` | ADV | span: [si]. | [[sì]] | |
| BOD2018 | 229-0 | `sì` | `sì` | ADV | span: [si]. | [[sì]] | |
| BOD2018 | 274-0 | `sì` | `sì` | ADV | span: [si] | [[sì]] | |
| BOD2018 | 358-0 | `sì` | `sì` | ADV | span: [si:] | [[sì]] | |
| BOA3017 | 852-10 | `te` | `te` | PRON | span: (ti) | con 'sti capelli pari matto quindi non [[te]] guardo | |
| BOA3017 | 939-10 | `te` | `te` | PRON | span: (ti) | cose mie non le tocchi cioè come [[te]] permetti | |
| TOD1005bis | 571-15 | `tempo` | `tempo` | NOUN | span: tempoa | stiamo parlando sempre di un sacco di [[tempo]] fa | |
| BOA3017 | 620-1 | `ti` | `ti` | PRON | span: xxx] | io [[ti]] ho detto che | |
| BOA3017 | 483-3 | `tornamo` | `tornare` | VERB | span: (torniamo) | la finiremo quando [[tornamo]] xxxxxx | |
| PBB004 | 722-0 | `vabbè` | `vabbè` | INTJ | span: beh | eh [[vabbè]] ma i privati non sono lì per | |
| BOD2009 | 189-4 | `x` | `x` | X | span: ca[xx] | ho portato via la [[x]] | |
| TOD1016 | 26-4 | `x` | `x` | X | span: xxxxare | sì mi ha detto [[x]] mh mh mh | |
| TOD1016 | 27-5 | `x` | `x` | X | span: xxxxxare | sì sì però è vero [[x]] | |
| TOD1005bis | 906-5 | `è` | `essere` | AUX | span: e, | la storia della lingua araba [[è]] | |

## 8. Segnaposto scritti come `[TOWN_NAME]`, non contati prima

In `form` c’è `[TOWN_NAME]`, `[PLACE_NAME]` o `[PERSON_NAME]` e nel lemma `@nome…`. Il conteggio dei segnaposto che avevo dato non li includeva.

| Conversazione | token_id | Forma | Lemma | UPOS | Proposta | Contesto | Correzione |
|---|---|---|---|---|---|---|---|
| BOA3017 | 579-1 | `[PERSON_NAME]` | `@nomepersona` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | davvero [[[PERSON_NAME]]] si chiama | |
| BOA3017 | 585-11 | `[PERSON_NAME]` | `@nomepersona` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | canzone di jason derulo che si chiama [[[PERSON_NAME]]] x | |
| BOA3017 | 572-5 | `[PLACE_NAME]` | `@nomeluogo` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | che sarebbe la tedesca di [[[PLACE_NAME]]] | |
| BOA3017 | 573-1 | `[PLACE_NAME]` | `@nomeluogo` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | tedesca [[[PLACE_NAME]]] ((ride)) | |
| BOD2018 | 112-7 | `[PLACE_NAME]` | `@nomeluogo` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | e la prima casa era in via [[[PLACE_NAME]]] | |
| BOD2018 | 134-5 | `[PLACE_NAME]` | `@nomeluogo` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | ma anche perché in via [[[PLACE_NAME]]] cioè via [PLACE_NAME] è una è una | |
| BOD2018 | 134-8 | `[PLACE_NAME]` | `@nomeluogo` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | anche perché in via [PLACE_NAME] cioè via [[[PLACE_NAME]]] è una è una via che è | |
| BOD2018 | 154-6 | `[PLACE_NAME]` | `@nomeluogo` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | perché questa casa comunque essendo zona [[[PLACE_NAME]]] e per andare in centro ti muovi | |
| BOD2018 | 20-3 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | io abito a [[[TOWN_NAME]]] e a piedi una decina di minuti | |
| BOD2018 | 25-4 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | eh nazionale che collega [[[TOWN_NAME]]] con altre altri paesi | |
| BOD2018 | 68-8 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | perché abito diciamo in una periferia cioè [[[TOWN_NAME]]] è piccola | |
| BOD2018 | 98-2 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | che poi [[[TOWN_NAME]]] è fatta tut~ cioè tutta in salita | |
| BOD2018 | 261-9 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | dove abito io che okay alla fine [[[TOWN_NAME]]] non è pistoia cioè a [TOWN_NAME] non | |
| BOD2018 | 261-15 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | fine [TOWN_NAME] non è pistoia cioè a [[[TOWN_NAME]]] non c' è assolutamente niente | |
| BOD2018 | 281-24 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | ma neanche in un centro piccolo come [[[TOWN_NAME]]] | |
| BOD2018 | 284-7 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | vabbè al di là non offre niente [[[TOWN_NAME]]] non mh cioè comunque continuano a lavorarci | |
| BOD2018 | 287-8 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | comunque rinchiudere tutta la mia vita a [[[TOWN_NAME]]] e non lo vorrò mai fare perché | |
| BOD2018 | 289-17 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | uscivo con i miei in centro a [[[TOWN_NAME]]] | |
| BOD2018 | 292-6 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | ma in realtà anch' io a [[[TOWN_NAME]]] | |
| BOD2018 | 293-7 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | cioè non ho ricordi che uscissi a [[[TOWN_NAME]]] o a [TOWN_NAME] con i miei | |
| BOD2018 | 293-10 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | ricordi che uscissi a [TOWN_NAME] o a [[[TOWN_NAME]]] con i miei | |
| BOD2018 | 297-1 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | però [[[TOWN_NAME]]] secondo me per quanto sia anche una | |
| BOD2018 | 314-7 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | mentre un paesin~ un piccolo centro come [[[TOWN_NAME]]] dove c' è una piazza e ci | |
| BOD2018 | 322-15 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | l' unica strada che collega pesaro a [[[TOWN_NAME]]] e | |
| BOD2018 | 349-15 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | facevo prima non mi piacerebbe vivere a [[[TOWN_NAME]]] o in un piccolo paese | |
| BOD2018 | 355-11 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | non pensavo nemmeno fosse più grande di [[[TOWN_NAME]]] | |
| BOD2018 | 357-9 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | non ho mai visto né pesaro né [[[TOWN_NAME]]] | |
| BOD2018 | 361-4 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | e che no beh [[[TOWN_NAME]]] in realtà conta quindicimila abitanti | |
| BOD2018 | 365-23 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | ne son più perché scappan tutti da [[[TOWN_NAME]]] perché non ti offre più niente invece | |
| BOD2018 | 372-2 | `[TOWN_NAME]` | `@nomepaese` | PROPN | uniformare lemma (PLACE_NAME / TOWN_NAME / …) e forma | tipo vicino [[[TOWN_NAME]]] non so se tipo ancona potrebbe esse | |
