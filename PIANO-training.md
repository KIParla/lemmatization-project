# Piano: lemmatizzatore, POS tagger, sentence splitter e parser

Stato rilevato il 2026-11-27.

- **Parte 1 (fasi 1–6), morfologia:** una pipeline in stile UD che riceve le forme ortografiche, le espande in parole sintattiche e ne predice UPOS e lemma, addestrata su tutti i dati di `wip/`. L'espansione usa regole e un piccolo modello di detection, prima del lemmatizzatore (vedi fase 2). Per ora **non si usa KIParlaForest**: l'uniformazione delle convenzioni si farà dopo.
- **Parte 2 (fasi 7–11), sintassi:** un sentence splitter e poi un parser a dipendenze, addestrati su KIParlaForest e altri treebank UD.

## Situazione di partenza

- **Dati:** 59 CSV con le stesse colonne, circa 281k token (escluse le sottorighe delle forme composte), in 42.705 unità. La lunghezza mediana è di 5 token, il 99% delle unità ne ha al massimo 27 e solo 36 ne hanno più di 40. La più lunga ne ha 62 (TOA3006, `tu_id` 109): ha 62 token anche nel TSV del modulo e dura circa 17 secondi. Senza `NVB` i valori cambiano poco (mediana 5, massimo 61). Il limite di `max_input_length` (128 nella configurazione esistente) si misura in subword e va verificato nella prova breve.
- **Squilibrio:** KIP ha 50 file, KIPasti 5, ParlaBO 2 e ParlaTO 2.
- **Righe incomplete:** circa 1.470 righe principali hanno UPOS o lemma vuoto, di cui 1.364 in BOD1001. Sono **tutte in unità con `code_variation`**.
- **Script di conversione:** `wip2machamp.py` è superato:
  - cerca la colonna `id`, che ora è `token_id`, quindi includerebbe sia `sulla` sia le sottorighe `su` e `la`;
  - elimina i token non annotati, lasciando buchi nelle frasi.
- **Output vecchi:** i file in `machamp_data/` sono del 26 ottobre e vanno rigenerati.
- **Ambiente:** il venv di MaChAmp ha torch 2.8.0 e transformers 4.56.0, ma l'interprete non parte. Probabilmente il link a Python 3.13 si è rotto con un aggiornamento.

## Decisioni da confermare

- [ ] Tutti i 59 file sono gold, cioè lemmi e UPOS corretti a mano?
- [ ] Vanno bene le assegnazioni degli split S-A e S-D della fase 3, e i blocchi continui in S-E?
- [ ] Nella fase 2, «non annotiamo le unità con code variation» vuol dire escluderle da train, dev e test? (vedi le conseguenze nella fase 2)
- [ ] Quale macchina remota si userà, e i dati KIParla possono esservi trasferiti?
- [ ] L'obiettivo principale è pre-annotare il corpus o pubblicare un modello valutato? Nel secondo caso servono più cura per il test e per la documentazione.

## Organizzazione del lavoro

| Chi | Che cosa | Passi della roadmap |
|---|---|---|
| **Ludovica** | Corregge in `wip/` gli errori dovuti a incoerenze di lemmatizzazione e a problemi di formato dei file, fissando le convenzioni necessarie | 2–3 |
| **Alessandro** | Sviluppa tutta la pipeline in locale su piccoli sottoinsiemi dei dati | 4–12, 22–24 |
| **Insieme** | Congelano la versione dei dati prima della GPU | 13 |

Materiale di partenza per le correzioni di Ludovica:

| Lista | Contenuto |
|---|---|
| [report-incoerenze/](report-incoerenze/report.md) | lemmi diversi per la stessa forma e UPOS, formato delle etichette, righe `a`/`b` senza riga principale. Il gruppo C contiene anche ambiguità legittime. |
| [DA-CONTROLLARE.md](DA-CONTROLLARE.md) | elenco aggiornato di ciò che resta da controllare e delle decisioni aperte |

Le correzioni vanno fatte in `wip/`. Gli script riscrivono i file dei report: gli appunti vanno tenuti in una copia. I casi delle unità con `code_variation`, escluse per ora dall'addestramento, hanno priorità più bassa.

**Obiettivo:** pipeline pronta in locale per passare su GPU nella **settimana dal 30 novembre 2026** e lanciare gli esperimenti completi.

Le due attività procedono in parallelo:

- **Un solo punto di modifica:** `wip/` viene modificato da Ludovica. Alessandro non corregge i dati a mano: segnala i problemi trovati da conversione e controlli.
- **Pipeline rigenerabile:** quando cambiano i dati, conversione, split e campioni si rigenerano con gli script. Finché le correzioni non sono finite, la conversione deve elencare le righe problematiche, senza scartarle in silenzio.
- **Condivisione:** Alessandro ha bisogno di questo piano, degli script dei report e delle versioni aggiornate di `wip/` nel repository, oltre ai file esterni (lessico in `../morphology-lexicon`, metadati dei moduli per generare gli split, treebank).
- **Controllo prima della GPU:** report rigenerati e problemi rimasti annotati; L0–L2 superati per i componenti da lanciare; split rigenerati e conteggi aggiornati; versione dei dati registrata.

**Ambito e priorità (da confermare).** «Tutta la pipeline» è inteso qui come comprensivo di splitter e parser. Per una sola settimana è un insieme ampio: la proposta è completare prima la morfologia fino a L1–L2 (passi 4–12), inclusi i file per l'error analysis, e poi la sintassi (22–24). Una parte non pronta non deve ritardare gli esperimenti di quelle pronte. La sintassi si può provare in locale con le convenzioni attuali di KIParlaForest; l'uniformazione resta al passo 25.

- [ ] Definire chi lancia gli esperimenti su GPU (passi 14–15 e seguenti) e chi controlla i file di error analysis.

## File per valutazione ed error analysis

Lo script di valutazione (passo 8) deve produrli automaticamente, ed essere provato già in L1. Una cartella per esecuzione, per esempio `results/<componente>/<split>/<esecuzione>/`:

| File | Contenuto |
|---|---|
| `report.md` | metriche principali, confronto con la baseline, risultati per tipo, modulo, numero di partecipanti e categoria di caso |
| `metrics.json` | le stesse metriche in formato leggibile dagli script, con configurazione, seed e versione dei dati |
| `predictions.conllu` | output completo; per il confronto resta disponibile il gold nella stessa tokenizzazione, o con allineamento esplicito |
| `errors.csv` | **il file da controllare**: una riga per errore |
| `confusions.csv` | coppie gold → predizione più frequenti, per UPOS, lemmi, etichette del detector e, per la sintassi, relazioni |

Colonne comuni di `errors.csv`:

- **Identificazione:** ID stabile dell'errore, conversazione, `tu_id`, `token_id` (e posizione della parola nel caso di forme composte), riga del file in `wip/`, parlante, split.
- **Contesto:** unità completa con il token evidenziato, forma.
- **Confronto:** valore gold, predizione del modello, predizione della baseline, tipo di errore.
- **Categorie:** forma mai vista nel train, forma composta, caso ambiguo, `X`.
- **Da compilare a mano:** `giudizio` (`errore del modello`, `errore del gold`, `convenzione da decidere`, `ambiguo o entrambi accettabili`, `errore di conversione o pipeline`), `correzione proposta`, `note`.

| Componente | Valori da confrontare e tipi di errore |
|---|---|
| Detector | divisione gold e predetta: divisione mancata, non dovuta o nel punto sbagliato |
| Tagger e lemmatizzatore | UPOS e lemma, gold e predetti: solo UPOS, solo lemma, entrambi |
| Pipeline di morfologia | distinguere dove nasce l'errore (detector, regole, tagger o ricomposizione) |
| Splitter | confini mancati o in più, con pause e unità di trascrizione |
| Parser | testa e relazione, gold e predette, con la frase completa |

Per la sintassi, al posto di `tu_id` e riga di `wip/` si usano `sent_id`, ID della parola e `KID`.

Regole per il controllo:

- [ ] Fare l'error analysis sul **dev**. I file del test si generano e si controllano solo dopo la valutazione finale: non devono guidare scelte su modelli, regole o convenzioni. Eventuali correzioni al gold del test vanno dichiarate, riportando i risultati prima e dopo.
- [ ] Mettere per primi i casi in cui più modelli o seed concordano tra loro e non col gold: sono buoni candidati a errori di annotazione, non errori accertati.
- [ ] Non scrivere i giudizi nel file rigenerato: compilarli in una copia e, nelle nuove esecuzioni, riportarli tramite l'ID, verificando che gold e predizione siano gli stessi.
- [ ] Correggere gli errori del gold in `wip/` e creare una nuova versione dei dati. Confrontare tra loro solo risultati ottenuti sulla stessa versione.
- [ ] Se gli errori sono troppi, partire dalle confusioni più frequenti e aggiungere un campione casuale, registrando come è stato scelto. Le percentuali dei vari tipi si stimano sul campione casuale.

## Roadmap: da zero alla versione finale

La **versione finale** è una pipeline che, a partire da una conversazione, divide le forme composte, assegna UPOS e lemmi, segmenta in frasi e produce l'analisi a dipendenze, con risultati misurati sul test e output ricontrollabile.

I passi sono in ordine. I dettagli sono nelle fasi indicate; i livelli L0–R2 sono descritti in «Modalità di lavoro».

### A. Preparazione

| # | Chi | Passo | Rif. | Fatto quando |
|---|---|---|---|---|
| ☐ 1 | da definire | Confermare le decisioni aperte: file gold, code variation, split, obiettivo, macchina remota e autorizzazione per i dati | decisioni | le risposte sono scritte nel piano |
| ☐ 2 | Ludovica | Fissare le convenzioni ancora aperte (`me`/`mi`, lemmi delle lettere in `X`, maiuscole, divisione delle preposizioni articolate) | fase 1 | sono documentate |
| ☐ 3 | Ludovica | Correggere `wip/`: sottorighe, righe senza `tu_id`, incoerenze dei lemmi, formato delle etichette | fasi 1–2 | i report sono stati rigenerati e i casi rimasti sono accettati e annotati |
| ☐ 4 | Alessandro | Ricreare l'ambiente locale con `uv`, spostare le configurazioni nel repository, togliere i percorsi assoluti | modalità di lavoro | MaChAmp parte in locale con versioni fissate |

### B. Dati e strumenti (in locale)

| # | Chi | Passo | Rif. | Fatto quando |
|---|---|---|---|---|
| ☐ 5 | Alessandro | Scrivere lo script di conversione in CoNLL-U e i controlli automatici | fase 2 | L0 passa e la conversione di tutti i file non dà errori |
| ☐ 6 | Alessandro | Scrivere lo script degli split (da S-A a S-E), salvare le liste e ricalcolare i conteggi | fase 3 | gli split si rigenerano identici e i vincoli sono controllati (per S-D, nessun parlante identificato in comune) |
| ☐ 7 | Alessandro | Scrivere lo script dei campioni | modalità di lavoro | i campioni L1–L3 contengono i casi particolari e nessuna unità di test |
| ☐ 8 | Alessandro | Scrivere lo script di valutazione (detector, UPOS e lemma, pipeline), che produce anche i file per l'error analysis | fase 5, «File per valutazione ed error analysis» | dà i risultati attesi su casi costruiti a mano e in L1 produce tutti i file |
| ☐ 9 | Alessandro | Scrivere le regole di divisione e ricomposizione e il transducer | fase 2 | L0 passa; copertura misurata |
| ☐ 10 | Alessandro | Preparare le baseline: transducer per il detector, coppia lemma+UPOS più frequente per il tagger | fasi 2 e 4 | hanno risultati sul dev di S-A |
| ☐ 11 | Alessandro | Scrivere lo script unico di lancio e il collegamento detector → regole → tagger → ricomposizione | fasi 2 e 6 | L1 passa dall'inizio alla fine |
| ☐ 12 | Alessandro | Provare detector e tagger sui campioni | modalità di lavoro | L2 passa; L3, se fatto, dà stime di tempi e memoria |
| ☐ 13 | Ludovica e Alessandro | Congelare una **versione dei dati di morfologia** (commit o tag e checksum) | modalità di lavoro | tutte le esecuzioni successive la indicano |

### C. Morfologia (su GPU)

| # | Chi | Passo | Rif. | Fatto quando |
|---|---|---|---|---|
| ☐ 14 | da definire | Preparare la macchina remota e fare la prova, compresa la ripresa | modalità di lavoro | R0 passa |
| ☐ 15 | da definire | Addestrare una volta detector e tagger su S-A | modalità di lavoro | R1 controllato; costi stimati e priorità fissate |
| ☐ 16 | da definire | Analizzare gli errori sul dev; se emergono errori di annotazione, correggerli e creare una nuova versione dei dati | fasi 1 e 5 | non restano problemi sistematici noti da risolvere |
| ☐ 17 | da definire | Fare Baseline2 (solo ISDT), dopo averlo armonizzato per questo compito | fasi 4 e 7 | risultati sul dev di S-A |
| ☐ 18 | da definire | Confrontare encoder e iperparametri sul dev; poi il pre-training, se previsto | fasi 2 e 4 | configurazione scelta e motivata |
| ☐ 19 | da definire | Addestrare il modello scelto con 3 seed | fase 4 | media e variabilità sul dev |
| ☐ 20 | da definire | Eseguire gli split diagnostici S-B–S-E e la curva di apprendimento | fasi 3 e 6 | risultati riportati con i loro limiti |
| ☐ 21 | da definire | Valutare sul **test di S-A**, a scelte concluse | fase 5 | report finale di morfologia, per componente e per pipeline |

### D. Sintassi

I passi 22–24 possono procedere in parallelo ai blocchi B e C.

| # | Chi | Passo | Rif. | Fatto quando |
|---|---|---|---|---|
| ☐ 22 | Alessandro | Scaricare i treebank dalla stessa release UD e controllare le licenze | fase 7 | versioni e licenze sono registrate |
| ☐ 23 | Alessandro | Armonizzare i treebank esterni e convertirli | fase 7 | l'output supera `validate.py` e la mappatura è documentata |
| ☐ 24 | Alessandro | Preparare fold, allineamento con i TSV dei moduli, campioni e baseline dello splitter | fasi 8–9 | L0–L2 passano per splitter e parser |
| ☐ 25 | da definire | Uniformare `wip/` e KIParlaForest; decidere se riaddestrare la morfologia e, in tal caso, ripetere i passi necessari | fase 7 | convenzioni allineate o differenze dichiarate |
| ☐ 26 | da definire | Addestrare e scegliere lo splitter (baseline, modelli A–C, dati francesi) | fase 9 | scelta fatta su dev e cross-validation |
| ☐ 27 | da definire | Addestrare e scegliere il parser (P0–P4, bilanciamento, eventuale multi-task) | fase 10 | scelta fatta su dev e cross-validation |
| ☐ 28 | da definire | Ripetere i modelli scelti con 3 seed | fasi 9–10 | media e variabilità |
| ☐ 29 | da definire | Valutare sul **test di KIParlaForest**, a scelte concluse: parser con input gold, poi con segmentazione predetta, poi pipeline completa | fase 11 | report finale di sintassi |

Prima del passo 29, controllare che nessun componente della pipeline abbia visto nel train le conversazioni del test di KIParlaForest.

### E. Versione finale e uso

| # | Chi | Passo | Rif. | Fatto quando |
|---|---|---|---|---|
| ☐ 30 | da definire | Integrare i componenti in un solo comando, con output CoNLL-U (conservando `KID` e `MISC`) e CSV nel formato di `wip/` | fasi 6 e 11 | funziona su una conversazione nuova senza interventi manuali |
| ☐ 31 | da definire | Decidere se riaddestrare su più dati la versione per la pre-annotazione | fase 6 | la scelta è documentata: le metriche del test valgono per i modelli valutati, non per quelli riaddestrati |
| ☐ 32 | da definire | Documentare modelli, dati, versioni, risultati e limiti; verificare le licenze prima di distribuire | tutte | un'altra persona può ripetere installazione e predizione |
| ☐ 33 | da definire | Pre-annotare un primo gruppo di conversazioni, correggerlo e decidere quando riaddestrare | fasi 6 e 11 | il ciclo di pre-annotazione e correzione è avviato |

### Punti di controllo

- **Dopo il passo 13:** dati e percorso locale sono pronti per la GPU.
- **Dopo il passo 15:** si decide quanti esperimenti sono sostenibili.
- **Dopo il passo 21:** la morfologia può essere usata per pre-annotare, anche se la sintassi non è finita.
- **Dopo il passo 32:** la versione finale è pronta.

Dopo aver visto i risultati di un test, non si usano per cambiare le scelte: una nuova versione valutata richiede di dichiararlo o un nuovo insieme di test.

## Modalità di lavoro: prima in locale su CPU, poi su GPU remota

Si sviluppa e si controlla tutto **in locale su CPU, con campioni piccoli**. Gli addestramenti completi si lanciano sulla **macchina remota con GPU**. Vale per entrambe le parti del piano.

**Regola:** i risultati sui campioni servono solo a trovare errori e stimare i costi. Non si usano per scegliere modelli o iperparametri, né si riportano come risultati.

### Livelli di prova

| Livello | Dove | Dati | Scopo | Si passa oltre quando |
|---|---|---|---|---|
| L0: casi di prova | locale | poche unità scelte a mano, senza modello | conversione, regole di divisione e ricomposizione, transducer, script degli split | i test automatici passano |
| L1: prova di funzionamento | locale | circa 200 unità di train e 50 di dev, 1–2 epoche | percorso completo: conversione → addestramento → predizione → CoNLL-U → valutazione | tutto gira da comandi ripetibili e l'output si ricarica e si valuta |
| L2: *overfit* | locale | circa 100 unità, valutate sugli stessi dati, più epoche | scoprire errori in colonne, etichette e allineamento | il modello impara quasi del tutto il campione; altrimenti va capito il motivo |
| L3: campione medio | locale, se i tempi lo permettono | circa 2.000 unità di train e un dev campionato, poche epoche | stimare tempi e memoria; controllare che le metriche migliorino | la loss scende e sono annotati tempi per epoca e memoria |
| R0: prova remota | GPU | campione L1 | ambiente, percorsi, uso della GPU, salvataggio, ripresa | L1 funziona anche in remoto |
| R1: un addestramento completo | GPU | train e dev di S-A | tempi, memoria, spazio su disco e prime metriche | il risultato è stato controllato, errori compresi |
| R2: esperimenti | GPU | split e confronti del piano | risultati | — |

Le dimensioni sono indicative. L0–R1 vanno percorsi per ciascun componente nuovo: detector, tagger e lemmatizzatore, splitter, parser. Dopo la prima volta si ripetono i livelli che la modifica può rompere.

Come riferimento, in locale nel settembre 2025 un addestramento MaChAmp su PoSTWITA (circa 5.400 frasi, `bert-base-multilingual-cased`, quattro compiti) ha richiesto circa 13 minuti per epoca su CPU. Dati, compiti e modello sono diversi: i tempi vanno rimisurati in L1 e L3.

### Campioni

- [ ] Generare i campioni con uno script e un seed fisso, salvando l'elenco delle unità. `max_sents` di MaChAmp non basta: limita il train alle prime frasi.
- [ ] Prendere il campione di train solo dal train dello split e quello di dev solo dal dev. **Il test non entra nei campioni.**
- [ ] Includere più conversazioni e tipi, e i casi particolari: forme composte con tutte le etichette del detector, casi ambigui (`dei`, `dai`, `fatti`), `X`, lettere accentate, unità lunghe. Controllare che ci siano, perché un campione casuale può non contenerne.
- [ ] Per L0 usare anche i casi problematici: righe senza `tu_id`, righe `a`/`b` senza riga principale, unità non contigue, `code_variation`, raddoppiamenti.

### Stesso codice in locale e in remoto

- [ ] **Un solo script di lancio**, con argomenti per esperimento, split, dimensione (`sample` o `full`), seed e dispositivo. In locale si usa `--device -1`; in remoto si indica la GPU. Senza questo argomento, `train.py` usa la GPU CUDA se disponibile, altrimenti la CPU.
- [ ] **Niente percorsi assoluti.** `kiparla.json` contiene percorsi di questo computer. Generare le configurazioni a partire da modelli con cartelle di dati, modelli e output definite per ogni macchina.
- [ ] **Configurazioni nel repository.** Le configurazioni KIParla ora sono file non tracciati nella copia di MaChAmp: spostarle in questo repository, distinguendo quelle di prova da quelle complete.
- [ ] **Versioni fissate:** ambiente `uv` con file di lock; versioni di Python, torch (compilazione CPU in locale, CUDA in remoto, compatibile con il driver) e transformers. Annotare il commit di MaChAmp (copia locale: `75fbbee`) ed eventuali modifiche come patch.
- [ ] **Dipendenze esterne alla cartella:** salvare nel repository le liste degli split, così in remoto non servono i metadati in `../moduli`; elencare gli altri file necessari (lessico del transducer, treebank, modelli pre-addestrati).
- [ ] **Tracciabilità:** per ogni esecuzione salvare commit del repository, configurazione, seed, versioni, macchina e impronta (*checksum*) dei dati convertiti.

### Passaggio alla macchina remota

Prima del primo trasferimento:

- [ ] **Autorizzazione per i dati:** verificare che i dati KIParla possano stare su quella macchina, chi può accedervi e quali licenze valgono per treebank e lessici.
- [ ] **Caratteristiche:** GPU e memoria, spazio su disco, eventuale sistema di code (per esempio SLURM), limiti di durata, accesso a internet.
- [ ] Portare il codice con git e rigenerare i dati in remoto; confrontare i checksum con quelli locali. Se in remoto manca internet, scaricare prima pacchetti e modelli.

Prima di lanciare molti calcoli:

- [ ] R0: controllare nel log che si usi davvero la GPU.
- [ ] **Interruzione e ripresa:** MaChAmp salva lo stato per `--resume` solo se la durata totale stimata supera i 45 minuti, e lo elimina a fine addestramento. Provare la ripresa su un'esecuzione che salvi lo stato, anche con il sistema di code.
- [ ] R1: annotare tempo per epoca, picco di memoria e dimensione degli output. Da questi stimare il costo degli esperimenti (componenti × encoder × split × seed) e **stabilire le priorità**: prima S-A con un seed; poi confronto degli encoder; poi i 3 seed del modello scelto; infine gli split diagnostici.
- [ ] Preparare un comando o uno script per il sistema di code, con log salvati su file.
- [ ] Riportare in locale configurazioni, log, metriche e predizioni, più i modelli migliori. Non versionare i modelli in git; decidere dove conservarli.

`batch_size` e `max_tokens` vanno adattati alla memoria. Cambiarli può cambiare i risultati: fissarli in R1 e usare gli stessi valori nelle esecuzioni da confrontare, annotando le eccezioni.

## Fase 1: controllo dei dati

- [ ] **Stato dell'annotazione.** Confermare che i file siano corretti a mano: le patch applicate (vedi `TODO.md`) non bastano a stabilirlo. Controllare anche che i `.review.csv` modificati siano allineati a `wip/`.
- [ ] **Incoerenze.** 432 coppie forma+UPOS hanno più di un lemma (conteggio preliminare). Molte sono ambiguità legittime, altre da rivedere. Il report è in [report-incoerenze/](report-incoerenze/report.md) (`python3 src/report_incoerenze.py`): usa criteri più restrittivi, quindi i conteggi differiscono da quelli qui sotto. Restano da fare le correzioni in `wip/`.

  | Forma | Lemmi trovati (occorrenze) |
  |---|---|
  | `me` PRON | `me` (587), `mi` (243): verificare il criterio |
  | `po'` ADV | `poco` (541), `po'` (3), `poi` (8) |
  | `tutti` DET | `tutto` (202), `tutti` (5) |
  | `d'` ADP | `di` (255), `da` (6), `d'` (4) |
  | `ho` AUX | `avere` (1076), `ho` (1) |
  | `qua` ADV | `qua` (296), `quo` (1) |


## Fase 2: conversione

- [ ] Riscrivere `wip2machamp.py` con le scelte seguenti.

| Caso | Proposta | Decisione |
|---|---| --- |
| Forme composte | Tenere solo la riga principale (`sulla`, `su+il`, `ADP+DET`) e scomporre dopo la predizione. Le combinazioni UPOS molto rare saranno difficili da imparare. | predire lemmi e upos delle forme scomposte e poi ricomporre con una regola |
| `NVB` (8.869: pause, risate) | Toglierli dall'input e assegnarli con una regola. | ok |
| `X` (4.591; nel campione, parole troncate) | Tenerli. | ok |
| Token senza lemma o UPOS | Tenerli nel contesto ed escluderli dalla loss, dopo aver verificato come farlo in MaChAmp. Se serve una modifica troppo invasiva, escludere l'intera unità. | per ora non annotiamo le unità che includono code variation |
| Input | Usare `form`, senza notazione Jefferson. | ok |
| Frasi | Una per `tu_id`, controllando l'ordine in caso di sovrapposizioni. Più avanti si può provare ad aggiungere contesto. | ok |

### Conseguenze delle decisioni

La colonna «Decisione» prevale sulla colonna «Proposta».

**Forme composte.** L'input è la forma ortografica (`sulla`), l'output sono le parole `su` e `la`, ciascuna con UPOS e lemma. Prima del tagger e del lemmatizzatore, un piccolo modello di **detection** riconosce le forme da dividere; la divisione segue regole.

Nella **prima versione dell'output** la riga di `sulla` non ha né lemma né UPOS, come le righe multiparola in CoNLL-U:

| ID | FORM | LEMMA | UPOS |
|---|---|---|---|
| 1-2 | sulla | _ | _ |
| 1 | su | su | ADP |
| 2 | la | il | DET |

Una regola, applicata dopo, può ricostruire sulla riga principale i valori del formato `wip/` (`su+il`, `ADP+DET`) a partire dalle parole.

#### Che cosa si divide

In italiano i casi essenziali sono due: preposizioni articolate e verbi con clitici. Nei dati (escluse le unità con `code_variation`) la distribuzione è:

| Tipo | Occorrenze | Note |
|---|---|---|
| preposizione + articolo | 8.379 | 48 forme, compresi alcuni troncamenti (`del~`, `nel~`) |
| verbo + clitici | 1.262 | 742 forme diverse: la classe del verbo è aperta, l'insieme dei clitici è chiuso |
| nesso di pronomi | 99 | per esempio `glielo`, `gliel'`: stessi clitici, senza verbo |
| `ecco` + clitici | 20 | per esempio `eccolo`, `eccotelo` |
| `teco` | 5 | annotato `te+co`: da controllare |

Le regole devono coprire anche nessi di pronomi ed `ecco` + clitici.

#### Ambiguità

- **Preposizione articolata o partitivo:** `dei` (68 occorrenze non divise), `delle` (63), `degli` (13), `del` (8), `della` (3). Nei dati il partitivo è `DET` e non si divide.
- **Preposizione articolata o verbo:** `dai` (115 occorrenze non divise, quasi tutte come verbo).
- **Terminazioni che sembrano clitici:** 18.490 token non divisi terminano come un clitico semplice, e 2.113 di questi sono `VERB` o `AUX`. La sola terminazione non basta.
- **Stessa forma, due analisi:** nei dati 9 forme sono sia divise (verbo + clitico) sia intere: tra queste `fatti`, `fatte`, `abituati`, `parli`, `figurati`, `fidati`, `girati`, `ammazzati`. Per le forme nuove possono esserci altri casi.
- Altri casi non divisi, come `ne` pronome, vanno gestiti dal detector. Vanno ricontrollate le divisioni isolate che sembrano errori (`ne` → `in+il`, `ai` → `ai+i`).

#### Componenti

1. **Candidati, con regole:** l'elenco chiuso delle preposizioni articolate, e i token che terminano con un clitico o una sequenza di clitici dell'elenco. L'elenco comprende le combinazioni (`me+lo`, `ce+ne`, `glie+lo`…).
2. **Detector:** compito `seq` di MaChAmp con `dbmdz/bert-base-italian-cased` e fine-tuning; input una TU di forme ortografiche. È separato dal tagger, che lavora sulle parole sintattiche. Le etichette indicano **dove dividere** con le lunghezze delle parti finali: nessuna divisione, preposizione + articolo, `2` (`far|lo`), `3` (`far|gli`), `2+2` (`dar|me|lo`), `4+2` (`da|glie|lo`). Sono 6 etichette invece di una per ciascuna delle circa 38 sequenze di clitici, la metà delle quali ha meno di 5 occorrenze. Con le sequenze attuali, dopo le correzioni proposte (esclusi i casi da decidere e i troncamenti): `2` 1.346, `2+2` 69, `3` 34, `4+2` 7.
3. **Divisione, con regole:** una tabella per le preposizioni articolate (`dei` → `di` + `i`). Per i clitici si staccano le parti della lunghezza indicata, controllando che siano nell'elenco (`farlo` → `far` + `lo`); le sottorighe conservano la grafia, e nel raddoppiamento la consonante in più si toglie (`fammi` → `fa` + `mi`). Se la divisione predetta non è ammessa dalle regole, il token non si divide e il caso viene segnalato.
4. **Tagger e lemmatizzatore** sulle parole ottenute. UPOS e lemmi non vengono dal detector.

Con questa soluzione si può tenere MaChAmp e non serve l'espansore di Stanza. Il codice MaChAmp locale non produce da sé le righe multiparola, quindi la divisione e la scrittura del CoNLL-U stanno in uno script tra detector e tagger.

#### Attività

- [x] Sottorighe uniformate in `wip/`. **Convenzione: conservano la grafia** (`farcela` → `far` + `ce` + `la`; raddoppiamento: `fammi` → `fa` + `mi`); `coll'` = `con+l'`. `gielo` = `glie+lo` e `don't` = `do+n't` sono accettati nello script. Il report segnala solo BOA1001 `200-5` (`dell~` = `di+l~`), troncamento da confermare. In 4 forme (BOA1006 `91-6`, BOA1010 `329-4` e `570-5`, BOA3021 `281-10`) i suffissi delle sottorighe sono `b`, `a`: l'ordine delle parole nel file è corretto. Prima di aggiornare il modulo, rigenerare le patch di `report-allineamento/ricostruito/` dai CSV attuali.
- [ ] Compilare e salvare l'elenco delle preposizioni articolate e delle sequenze di clitici, comprese elisioni e troncamenti. Verificare la copertura sulle forme annotate.
- [ ] **Baseline del detector: un modello a regole di tipo transducer**, che da una forma ortografica produce le divisioni ammesse (`farlo` → `far+lo`, `sulla` → `su+la`), con le stesse regole per clitici, grafia e raddoppiamento.
  - **Lessico:** `../morphology-lexicon/data/it_ud_lexicon.or.tsv` (Morph-it! integrato con i lessici estratti dai treebank UD). Come ospiti verbali si accettano le voci `VERB`/`AUX` che possono avere un clitico dopo il verbo (infinito, gerundio, participio, imperativo), più `fa`, `da`, `di`, `sta`, `va`. `ecco` e i nessi di pronomi stanno in un elenco chiuso.
  - **Copertura misurata:** il lessico con questo filtro, insieme ai cinque ospiti aggiunti, contiene l'ospite di 1.282 verbi con clitici su 1.312 (97,7%) nelle unità senza `code_variation`, troncamenti esclusi. Mancano per esempio alcuni infiniti apocopati (`sceglier`, `discuter`, `riformattar`) e `arriveder`. La misura usa le sottorighe attuali, ancora da uniformare, e dice solo se l'ospite c'è, non se tutta la divisione è corretta.
  - **Sovragenerazione:** con il filtro, 3.276 token non divisi su 256.623 ricevono comunque almeno un'analisi con clitici; senza filtro sono 5.956. Il filtro perde un solo ospite in più. Le preposizioni articolate non sono in questo conteggio.
  - Il lessico unito marca le forme come `farlo` con il lemma del verbo, senza indicare il clitico: la divisione deve venire dalle regole.
  - **Licenza:** il lessico unito deriva anche da ISDT e PoSTWITA, che hanno licenze non commerciali (`NC-SA`). Va verificata prima di distribuire il transducer.
  - Da definire: come scegliere quando le analisi sono più di una (`dei`, `dai`, `fatti`). La proposta è l'analisi più frequente nel train; in mancanza di dati, una priorità fissa e dichiarata.
  - Da riportare: copertura (l'analisi corretta è tra quelle generate) e accuratezza dopo la scelta, anche sulle forme mai viste.
- [ ] Addestrare il detector con gli stessi split di S-A e confrontarlo con la baseline. Confrontare sul dev anche BERT italiano XXL cased. Guardare soprattutto il recall sui clitici: sono circa 1.500 esempi, contro più di 8.000 preposizioni articolate.
- [ ] I partitivi non divisi sono pochi (circa 150): controllarli e, se servono altri esempi, valutare dati esterni dopo aver verificato che seguano la stessa convenzione.
- [ ] Convertire i dati in CoNLL-U, con la riga multiparola (`_` per lemma e UPOS) seguita dalle parole. In train, dev e test `NVB` è escluso e le etichette composte non compaiono.

**Code variation.** Interpretazione da confermare: le unità con almeno un token con `code_variation` si escludono per intero.

- Sono 1.076 unità con 11.859 token (circa il 4%), di cui 640 in BOD1001.
- Così spariscono tutti i token senza lemma o UPOS, e non serve mascherare la loss.
- Si perdono però 10.392 token annotati. L'esclusione riguarda anche le unità con parole in altre lingue (inglese, latino, spagnolo), non solo il dialetto. Se si volesse escludere solo il dialetto, il filtro andrebbe definito sui valori di `code_variation`.
- Il modello non sarà valutato su queste unità. In pre-annotazione vanno riconosciute e lasciate vuote, o marcate. Nelle conversazioni nuove il riconoscimento dipende dalla presenza di `code_variation` nell'input.

- [ ] Aggiungere controlli automatici su conteggi ed etichette ammesse; verificare che nel convertito le righe multiparola abbiano lemma e UPOS `_` e che non compaiano etichette composte.
- [x] **Righe senza `tu_id` compilate** in `wip/`: 5 con la ricostruzione delle unità e le altre 51 con la regola: `tu_id` dal prefisso del `token_id` (`19-2` → unità 19) e **speaker uguale per tutta l'unità**. Non restano righe principali senza `tu_id` o speaker. La conversione deve comunque controllarlo. Le note su queste righe nella fase 3 (conteggi delle unità approssimati) si risolvono ricalcolando i conteggi.
- [ ] **Controllare in conversione che ogni unità abbia un solo speaker.** Le 5 unità con due speaker sono state corrette in `wip/` dopo il confronto con TSV ed `.eaf` dei moduli (BOA1001 580, BOA1009 107, BOA3017 397, BOC1001 55, TOA3008 936). Nei TSV di BOC1001 (`55-9`, BO089) e TOA3008 (`936-15`, `TO`) restano due speaker: da correggere nel modulo KIP.
- [x] **Speaker allineati al modulo** in 127 unità (162 righe), dove il TSV precedente alle patch ha, con lo stesso `tu_id`, lo stesso testo e lo speaker del modulo.
- [ ] **TSV del modulo KIP da correggere: BOA3018, BOA3021, TOA1006, TOC1006.** `wip/` ha un ordine diverso tra unità che iniziano nello stesso istante, e le patch hanno applicato il testo per ID. In TOC1006 (unità 14 e 15) lo scambio non lasciava unità con più speaker. Vedi [report-allineamento/](report-allineamento/report.md).
  - **Ricostruzione pronta e provata in una cartella di prova**, in `report-allineamento/ricostruito/` (`python3 src/confronto_unita.py`, poi `python3 src/ricostruisci_unita.py`): `wip/` rinumerati, patch rigenerate e TSV risultanti. Nei TSV ricostruiti non ci sono unità con più speaker, gli speaker sono quelli originali e il testo corrisponde ai CSV ricostruiti (senza distinguere punteggiatura, maiuscole e divisioni tra parole).
  - Le pagine online confermano speaker per tutte le unità con parlato; le unità solo non verbali non sono online. L'ordine online tra unità simultanee è ancora diverso: non è un riferimento per gli ID. Il riferimento è il TSV precedente alle patch.
  - Abbinamenti ambigui (32 tra le unità con ID cambiato), controllati con le pagine `_jefferson.html` (salvate in `report-allineamento/online/`) e con i tempi. La notazione Jefferson ne conferma 14. Per tutte le 116 unità con ID cambiato, l'unità proposta inizia nello stesso istante di quella che in origine aveva l'ID di `wip/`: questo criterio lascia un solo candidato in 31 casi ambigui su 32 (è un criterio ricavato dagli scambi osservati, non una prova indipendente). Il caso restante sono le due risate simultanee di BOA3021 (originale: 1875 BO157, 1876 BO158; in `wip/` entrambe BO158): la ricostruzione mantiene gli speaker originali.
  - Decisioni applicate: `form` conserva la forma pronunciata (in TOA1006 ripristinati `son`, `van`, `sto`, `ste`, `abbiam`, 7 token) e, nei 41 token ripristinati, `xx` o più lettere come nell'originale. In BOA3021 `455-1` resta `parlando`, correzione del refuso `parlanddo`.
  - [x] **Sostituiti in `wip/`** i quattro CSV con le copie ricostruite. Gli script `confronto_unita.py` e `ricostruisci_unita.py` sono serviti per questa correzione: non rilanciarli, perché riscriverebbero i report (`ricostruisci_unita.py` si ferma se il confronto non corrisponde più a `wip/`). Le patch da applicare al modulo sono quelle in `report-allineamento/ricostruito/`.
  - [ ] Applicare al modulo: ripristinare i quattro TSV alla versione precedente alle patch, applicare patch e `.pos.patch`, rilanciare `sync.py`. **Prima controllare le modifiche non committate** nel modulo (c'è anche TOC1006) per non perderle. Non fare push di `dev` prima della correzione.
- [x] **Numerazione stabile nei tools** (modifiche non committate in `../tools`): alla prima numerazione le unità con lo stesso inizio si ordinano per fine, speaker e testo, non per ordine dei tier; `make_patch.py` e `wip2tsv.py` si fermano se le unità non corrispondono (`unit_check.py`). Gli ID già assegnati continuano a essere conservati da `reconcile.py`.

- [ ] Non usare il TSV su `dev` di queste quattro conversazioni come riferimento (speaker, tempi, allineamento per lo splitter) finché non è corretto.
- [ ] Raggruppare le righe per `tu_id`, non per righe consecutive: in 90 casi le righe di una stessa unità riprendono dopo quelle di un'altra.
- [ ] Non riconoscere le sottorighe solo dal suffisso `a`/`b`: in BOD1011 e BOD2007 ci sono 18 righe di questo tipo senza riga principale (es. `744-0a` `per`, `744-0b` `cui`), da tenere come token (vedi `report-incoerenze/`).

## Fase 3: split

Proponiamo vari split tenendo in considerazione il tipo di conversazione e il numero di partecipanti. La divisione è sempre per conversazione.

### Distribuzione dei dati

Tipo e numero di partecipanti vengono da `metadata/conversations.tsv` dei moduli. I token escludono `NVB` e le unità con `code_variation`, contando le forme composte come un solo token.

| Tipo                          | Partecipanti | Conversazioni | Token       |
| ----------------------------- | ------------ | ------------- | ----------- |
| lezione                       | 1            | 9             | 80.763      |
| lezione                       | 2            | 1 (BOD1001)   | 6.211       |
| conversazione libera          | 2            | 10            | 39.162      |
| conversazione libera          | 3+           | 4             | 39.956      |
| conversazione libera a tavola | 2            | 5             | 21.805      |
| intervista semistrutturata    | 2            | 5             | 23.506      |
| intervista semistrutturata    | 3+           | 3             | 11.782      |
| ricevimento                   | 2            | 12            | 15.499      |
| ricevimento                   | 3+           | 5             | 12.359      |
| esame                         | 2            | 5             | 10.112      |
| **Totale**                    |              | **59**        | **261.155** |

### S-A: split stratificato (principale)

Serve a scegliere il modello e a dare il risultato finale. Usa le conversazioni di `wip/`, senza vincoli legati agli split di KIParlaForest.

| Tipo, partecipanti       | Dev     | Test             |
| ------------------------ | ------- | ---------------- |
| lezione, 1               | TOD1002 | BOD1005          |
| conversazione libera, 2  | TOA3010 | BOA3015          |
| conversazione libera, 3+ | BOA3021 | BOA3017          |
| a tavola, 2              | KPN014  | KPC003           |
| intervista, 2            | PBC007  | BOD2018          |
| intervista, 3+           | —       | PTA002           |
| ricevimento, 2           | BOA1009 | BOA1003, BOA1008 |
| ricevimento, 3+          | BOA1011 | BOA1025          |
| esame, 2                 | BOC1005 | BOC1009          |

Tutto il resto va in train, compreso BOD1001.

| Split | Conversazioni | Token   | Quota |
| ----- | ------------- | ------- | ----- |
| train | 41            | 192.852 | 73,8% |
| dev   | 8             | 40.467  | 15,5% |
| test  | 10            | 27.836  | 10,7% |

- Alcuni strati hanno pochi token nel test (ricevimenti, PTA002 con circa 800): i risultati per strato saranno indicativi. Per il dev delle interviste con 3+ partecipanti non restano abbastanza conversazioni.
- ParlaBO è presente in train e dev ma non nel test; ParlaTO in train e test ma non nel dev.
- **Parlanti condivisi con il train:** nel dev 2 su 17 (BO026, BOR005); nel test 6 su 23 (BO026, BO032, BO117, BO139, BO145, TO999; controllare se `TO999` è un codice generico). BO026 compare anche nei ricevimenti del test. Il test quindi non misura solo la generalizzazione a parlanti nuovi. S-D controlla questo aspetto.

### S-B: un tipo escluso alla volta (generalizzazione per tipo)

Per ogni tipo, addestrare su tutti gli altri e valutare su quello escluso. Misura che cosa succede con un genere non visto, utile per decidere che cosa annotare dopo. Tipi: lezione, conversazione libera (con e senza pasto, da provare anche separate), intervista, ricevimento, esame.

### S-C: numero di partecipanti

- Prima di tutto, riportare i risultati di S-A per monologo, 2 e 3+ partecipanti.
- Come esperimento aggiuntivo: addestrare su monologhi e conversazioni a 2, e valutare su quelle a 3+.
- Il numero di partecipanti è legato al tipo (i monologhi sono tutte lezioni): le differenze non si possono attribuire solo a uno dei due fattori.

S-B, S-C, S-D e S-E sono diagnostici: si usa la configurazione scelta su S-A, senza ottimizzarla di nuovo. Il detector e la baseline si valutano sugli stessi split; il transducer, il lessico di frequenze e ogni scelta basata sui dati usano solo il train dello split considerato.

### S-D: parlanti disgiunti

Nessun parlante compare in due insiemi diversi tra train, dev e test. Le conversazioni che condividono parlanti, anche indirettamente, formano un gruppo che va tutto nello stesso insieme: ci sono 35 gruppi, e il più grande ha circa il 7,5% dei token. Per i parlanti si usa l'unione della colonna `speaker` e dei metadati. `TO999` è trattato per prudenza come una sola persona.

| Insieme | Conversazioni |
|---|---|
| dev (8) | BOA3004, BOC1001, BOD1005, BOD2005, KPC003, PTB005, TOA1006, TOA3010 |
| test (10) | BOA1017, BOA3016, BOA3017, BOA3018, BOC1005, BOD1011, BOD2009, KPC001, PTA002, TOC1006 |
| train (41) | tutte le altre |

| Split | Token | Quota |
|---|---|---|
| train | 181.526 | 69,9% |
| dev | 38.686 | 14,9% |
| test | 39.485 | 15,2% |

- **Parlanti sconosciuti** (`???`, `_`, `TO`): non indicano una persona e non si usano per formare i gruppi. I loro token si tolgono da dev e test (1.458 token, già esclusi dai conteggi). Restano nel train: non si può quindi garantire che dietro uno di questi codici non ci sia un parlante di dev o test.
- Mancano alcune combinazioni di tipo e numero di partecipanti: lezioni a 2 (c'è solo BOD1001, in train), ricevimenti a 2 nel dev, ricevimenti 3+ nel test. Il dev delle interviste a 2 ha solo 237 token.
- ParlaBO è solo nel train; ParlaTO è in dev e test ma non nel train.
- L'assegnazione è stata cercata automaticamente (ricerca casuale, seed 42), puntando a 70/15/15 e alla copertura dei tipi. Non è l'unica possibile.
- Il confronto con S-A non isola l'effetto dei parlanti, perché i due test contengono conversazioni diverse. Confrontare anche, nel test di S-A, i risultati dei parlanti presenti e assenti nel train.

### S-E: 70/15/15 dentro ogni conversazione (controllo)

È lo split più semplice: **ogni conversazione** è divisa in 70% train, 15% dev e 15% test.

- La proposta è usare **blocchi continui**, nell'ordine delle unità: la prima parte nel train, poi il dev, infine il test. Le unità non si spezzano; ogni unità va nell'insieme in cui cade il suo punto centrale, in base ai token. Rispetto a un'estrazione casuale, riduce le unità vicine distribuite tra insiemi diversi. In cambio, dev e test contengono solo la parte centrale-finale e finale delle conversazioni.
- Sul totale: train 182.817 token (70,0%), dev 39.214 (15,0%), test 39.124 (15,0%). Le quote nelle singole conversazioni sono approssimate.
- Ogni conversazione, e quindi ogni tipo e modulo, contribuisce ai tre insiemi, ma **parlanti, argomenti e lessico sono condivisi**. Serve come controllo, e i risultati non misurano la generalizzazione a conversazioni o parlanti nuovi.
- I modelli addestrati su S-E vedono nel train parti di tutte le conversazioni: non vanno usati per valutare la pipeline sul test di KIParlaForest.

- [ ] Scrivere uno script che generi tutti gli split e salvare nel repository le liste dei file (per S-E, delle unità).

## Fase 4: addestramento

- [ ] **Ambiente:** ricrearlo con `uv`, fissando le versioni, in locale e in remoto (vedi «Modalità di lavoro»).
- [ ] **Baseline1:** per ogni forma, scegliere la coppia lemma+UPOS più frequente nel train.
- [ ] **Baseline2:** training solo su ISDT, valutato sugli stessi dev e test. Usa le parole sintattiche, coerentemente con la decisione sulle forme composte. Prima serve la parte di armonizzazione della fase 7 che riguarda questo compito: togliere la punteggiatura, uniformare la grafia e allineare o dichiarare le differenze nei lemmi e negli UPOS. Riportare a parte `X`, che in KIParla marca le parole interrotte.
- [ ] **Prove locali (L1–L3):** verificare formato, lunghezze (in subword), tempi e memoria prima di passare alla GPU. I confronti, il pre-training e il modello finale qui sotto si eseguono in remoto.
- [ ] **Primo modello:** `upos` come `seq` e `lemma` come `string2string`, con `dbmdz/bert-base-italian-cased`.
  - **Perché cased:** non per le maiuscole, perché le forme in `wip/` sono quasi tutte minuscole (31 eccezioni su circa 272k token). Il motivo sono gli **accenti**: nella prova con transformers 4.56.0, il tokenizer di `bert-base-italian-uncased` li elimina (`è e` → `e e`; `sì si dà da` → `si si da da`; `città` → `citta`). Si perderebbero distinzioni utili per UPOS e lemma, come `è`/`e`. Il modello cased le mantiene. Circa l'8,5% dei token contiene una vocale accentata.
  - La scelta nella configurazione di maggio non risulta motivata. Forzare `strip_accents=False` sul modello uncased non lo renderebbe per forza adatto, e non è stato provato.
- [ ] **Confronti sul dev:** BERT italiano XXL cased, UmBERTo e XLM-RoBERTa (per ciascuno, controllare prima come il tokenizer tratta gli accenti). Poi, sul migliore, learning rate e peso dei due compiti.
- [ ] **Pre-training** su PoSTWITA o ISDT (esperimento successivo: prima vanno allineate le convenzioni).
- [ ] **Modello finale:** ripeterlo con 3 seed e riportare media e variabilità.


## Fase 5: valutazione

- **Metriche:** accuratezza UPOS, accuratezza lemma ed entrambi corretti, escludendo `NVB` (comprese le pause, con lemma `PAUSE`). Sono calcolate sulle parole sintattiche con scomposizione gold.
- **Detection ed espansione:** precisione, recall e F1 delle forme da dividere, con il punto di divisione corretto, e correttezza delle parole prodotte. Risultati separati per candidati ambigui (partitivi, `dai`, forme verbali che sembrano avere un clitico) e per forme con clitici mai viste. L'accuratezza complessiva non basta, perché quasi tutti i token non vanno divisi.
- **Pipeline completa:** espansione, UPOS e lemma tutti predetti, valutati sulle parole sintattiche in CoNLL-U; a parte, l'accuratezza dopo la ricomposizione nel formato di `wip/`.
- **Dettagli:** F1 per UPOS e risultati su forme mai viste, forme composte, `X`, tipo di conversazione, numero di partecipanti e modulo. Dialetto e altre lingue restano fuori finché le unità con `code_variation` sono escluse.
- **Errori:** matrice di confusione e confusioni di lemma più frequenti.
- **Test:** usarlo solo alla fine, con le scelte fatte sul dev. Il test di S-A copre più tipi di conversazione, ma è quasi tutto KIP: per la generalizzazione guardare anche S-B.
- **Soglie:** fissarle dopo la baseline. I benchmark sull'italiano scritto o sui tweet non sono confrontabili direttamente.

## Fase 6: uso sulle conversazioni mancanti

- [ ] Scrivere uno script che esegua la pipeline, ricomponga con la regola lemmi e UPOS sulla riga principale, reinserisca `NVB`, ricrei le sottorighe `a`/`b` e produca CSV nello stesso formato di `wip/`. Le unità con `code_variation` vanno lasciate vuote o marcate. L'output va tenuto separato dal gold.
- [ ] Fare una curva di apprendimento (25%, 50%, 75%, 100% del train) per capire quanto serve annotare ancora.
- [ ] Pre-annotare le conversazioni non iniziate (277 secondo `TODO.md`), dando priorità ai moduli con errori peggiori. Dopo ogni gruppo corretto, riaddestrare.

## Primo traguardo

Completare le **fasi 1–3 e le prove locali (L0–L2), poi le baseline, il detector delle forme composte e un primo modello in remoto (R0–R1)**. L'analisi degli errori di questo modello aiuta anche a trovare annotazioni incoerenti nel train.

---

# Parte 2: sintassi

## Pipeline prevista

1. Input: i token di una conversazione, con parlante, unità di trascrizione (TU) e tempi.
2. Espansione delle forme composte in parole sintattiche (`sulla` → `su` + `la`, fase 2).
3. Tagger e lemmatizzatore sulle parole sintattiche (parte 1).
4. Sentence splitter.
5. Parser a dipendenze sulle parole sintattiche, una frase alla volta.

All'inizio splitter e parser usano solo le forme, quindi non dipendono dagli errori del tagger. Se UPOS e lemmi vengono aggiunti come input, nel train vanno usate predizioni ottenute con *jackknifing*, non le etichette gold. L'ordine tra splitter e tagger si può rivedere se si prova a dare al tagger la frase come contesto al posto della TU.

## Fase 7: dati per la sintassi

### KIParlaForest

Copia locale in `../UD_Italian-KIParlaForest`.

| Split | Frasi | Parole | Conversazioni |
|---|---|---|---|
| train | 1.211 | 13.156 | PBB004, TOD1005bis |
| dev | 141 | 1.388 | BOA1009 |
| test | 1.129 | 10.172 | BOA1003, BOA1008, BOA3017, BOD2018 |

- Le frasi partono dalle TU, ma possono unirne più di una (separate da `|` in `text_conversationanalysis`: 480 frasi su 1.211 nel train, 266 su 1.129 nel test) o spezzarne una (suffissi `a`, `b` nel `sent_id`).
- Non c'è punteggiatura. I comportamenti non verbali sono esclusi e le pause brevi sono in `PauseAfter=Yes`.
- Non tutte le TU originali sono nel treebank.
- Nel train ci sono una lezione e un'intervista, ma nessuna conversazione libera o ricevimento. Il dev è piccolo.

### Altri treebank UD

| Treebank | Lingua e genere | Frasi nella copia locale | Licenza | Uso proposto |
|---|---|---|---|---|
| French-Rhapsodie | francese parlato | 3.209 | CC BY-SA 4.0 | splitter e parser |
| French-ParisStories (da valutare) | francese parlato | 2.776 | CC BY-SA 4.0 | splitter e parser |
| Italian-ISDT | italiano scritto (leggi, notizie, wiki) | 14.167 | CC BY-NC-SA 3.0 | parser |
| Italian-PoSTWITA | italiano, social | 6.712 | CC BY-NC-SA 4.0 | parser |
| Italian-ParlaMint | italiano, parlamento | 701 | CC BY-SA 4.0 | parser |
| Altri treebank italiani (VIT, ParTUT, TWITTIRO, MarkIT, Valico, PUD, Old…) | vari | da scaricare | da controllare | parser, dopo verifica; `Old` è probabilmente troppo distante |

- [ ] Scaricare tutti i treebank dalla **stessa release UD** e annotarne versione, split e licenza: le copie locali hanno date diverse.
- [ ] Mantenere gli split ufficiali. Usare per il train solo le parti di train; dev e test esterni non entrano nella selezione del modello per KIParla.
- [ ] **Controllare le licenze** prima di distribuire dati o modelli: ci sono licenze `NC-SA` e `SA`, e la loro combinazione va verificata.

### Armonizzazione

- [ ] **Uniformare `wip/` e KIParlaForest** (rimandato dalla parte 1). Il README del treebank dichiara convenzioni da confrontare: le parole interrotte sono `X` con lemma uguale alla forma (in `wip/` il lemma di `X` è in genere `x`), il lemma di tutti gli articoli è `il` e quello dei clitici è la loro forma, con `l'` → `lo` (riguarda anche `me`/`mi`).
- [ ] **Confrontare le 7 conversazioni comuni** (BOA1003, BOA1008, BOA1009, BOA3017, BOD2018, PBB004, TOD1005bis) per trovare errori e differenze di convenzione.
- [ ] **Punteggiatura:** rimuoverla da tutti i treebank esterni, Rhapsodie compreso (8.821 token `PUNCT` nella copia locale). Rinumerare i token, aggiornare le teste e riattaccare gli eventuali dipendenti della punteggiatura. Se resta, il modello impara indizi che in KIParla non ci sono.
- [ ] **Grafia:** uniformare maiuscole e apostrofi a KIParla, e ricostruire `# text` di conseguenza.
- [ ] **Relazioni:** confrontare inventario, sottotipi e criteri, soprattutto per `reparandum`, `discourse`, `parataxis`, `conj` e `dislocated`. Salvare in un file la tabella di mappatura. Controllare in particolare come Rhapsodie annota disfluenze e riformulazioni.
- [ ] **UPOS, lemmi e parole multiple:** verificare la compatibilità con KIParlaForest.
- [ ] **Relazioni tra frasi:** `Backchannel` e `Coconstruct` (in `MISC`) collegano frasi diverse. Il primo parser non le predice; vanno conservate e dichiarate fuori dalla valutazione.
- [ ] Scrivere lo script di conversione, validare l'output con `validate.py` di UD e rendere ripetibile la preparazione.

## Fase 8: split e validazione

- [ ] Tenere il test di KIParlaForest per la sola valutazione finale. I componenti usati nella pipeline (detector, tagger, lemmatizzatore) non devono avere visto queste conversazioni: va ricontrollato se cambia lo split della parte 1 (in S-A, BOA1003, BOA1008, BOA3017 e BOD2018 sono nel test).
- [ ] Dato che il dev ha solo 141 frasi, valutare le scelte principali con una *cross-validation* per conversazione su train e dev (3 fold: PBB004, TOD1005bis, BOA1009). I fold sono pochi e diversi per genere: riportare i risultati separati.
- [ ] Valutare se annotare una conversazione libera o un ricevimento in più da aggiungere al train.
- [ ] Nei dati esterni aggiunti a KIParla non devono rientrare le conversazioni del test, per esempio tramite release precedenti di KIParlaForest.

## Fase 9: sentence splitter

**Compito:** etichettare ogni token come inizio o continuazione di frase.

- [ ] **Sequenza di input:** i token dello stesso parlante in ordine temporale, a finestre sovrapposte. Verificare sul gold che le frasi siano sequenze contigue con questo ordinamento, anche con sovrapposizioni e co-costruzioni.
- [ ] **Allineamento:** ricostruire i confini sui TSV completi del corpus usando `KID`. Le TU assenti dal treebank non hanno annotazione: vanno escluse dalla loss e non vanno unite le parti ai due lati.
- [ ] **Baseline:** una frase per TU. Seconda baseline: regole su pausa, intonazione e distanza temporale tra TU.
- [ ] **Modello A:** solo token (`seq` in MaChAmp).
- [ ] **Modello B:** aggiungere il confine di TU, che può cadere sia dentro sia alla fine di una frase.
- [ ] **Modello C:** aggiungere pause, intonazione, prolungamenti e intervalli temporali. Verificare prima come passare queste informazioni al modello.
- [ ] **Dati francesi:** confrontare solo KIParlaForest con KIParlaForest + Rhapsodie (poi ParisStories), con encoder multilingue. Nei dati esterni mancano le TU di KIParla: gestire la caratteristica come assente.
- [ ] **Dati italiani scritti:** non usarli nel primo esperimento, perché senza punteggiatura e senza parlato è dubbio che aiutino la segmentazione. Provarli solo come confronto.
- [ ] **Metriche:** precisione, recall e F1 sui confini, e quota di frasi esattamente corrette. Separare i confini che coincidono con un confine di TU da quelli interni, e le TU da unire. Non contare i confini ovvi a inizio e fine sequenza.

## Fase 10: parser

- [ ] **Modello:** compito `dependency` di MaChAmp, con input già diviso in parole sintattiche.
- [ ] **Encoder:** confrontare un BERT italiano con XLM-RoBERTa. Per il francese serve un encoder multilingue.
- [ ] **Esperimenti**, aggiungendo una fonte alla volta e valutando sempre su KIParla:

| Esperimento | Dati di train |
|---|---|
| P0 | KIParlaForest |
| P1 | P0 + treebank italiani |
| P2 | P0 + Rhapsodie |
| P3 | P0 + treebank italiani + Rhapsodie |
| P4 | migliore + ParisStories |

- [ ] **Bilanciamento:** ISDT ha molte più frasi di KIParlaForest. Confrontare concatenazione, campionamento bilanciato (`sampling_smoothing`) ed embedding del dataset.
- [ ] **Altra strategia:** pre-training sui treebank esterni e poi fine-tuning su KIParlaForest.
- [ ] **Multi-task:** confrontare il parser separato con un modello congiunto con UPOS (ed eventualmente lemma). La parte 1 ha molti più dati morfologici e unità diverse (TU e token ortografici): un modello congiunto richiede una conversione comune.
- [ ] **Metriche:** UAS e LAS, con e senza sottotipi. Risultati per relazione (`root`, `reparandum`, `discourse`, `conj:reform`, `parataxis`, `dislocated`), per lunghezza della frase, per conversazione e sugli archi non proiettivi (presenti in 57 frasi del test).
- [ ] Ripetere il modello scelto con 3 seed.

## Fase 11: pipeline completa e pre-annotazione

- [ ] Valutare il parser in tre condizioni: frasi e parole gold; segmentazione predetta su parole gold; pipeline interamente predetta, comprese le forme composte. La differenza mostra dove si perdono punti.
- [ ] Per la valutazione end-to-end usare lo script `conll18_ud_eval.py`, che allinea segmentazioni diverse, dopo aver verificato che gestisca l'ordine dei token tra gold e predizioni.
- [ ] Produrre CoNLL-U che conservi `KID`, parlante, tempi e gli altri attributi di `MISC`, validato con `validate.py`.
- [ ] Pre-annotare nuove conversazioni, correggerle (prima la segmentazione, poi le dipendenze) e riaddestrare a gruppi. Dare la priorità ai generi assenti dal train.

## Decisioni da confermare per la sintassi

- [ ] I confini di frase di KIParlaForest sono il riferimento per lo splitter?
- [ ] Il parser deve predire anche `Backchannel` e `Coconstruct` in una fase successiva?
- [ ] Aggiungere ParisStories oltre a Rhapsodie?
- [ ] I modelli saranno distribuiti? La risposta incide sulla scelta dei treebank in base alle licenze.

## Traguardi per la sintassi

Ogni modello segue i livelli di «Modalità di lavoro»: prove locali su campioni e poi GPU remota.

1. Conversione e armonizzazione dei treebank.
2. Baseline per TU e splitter solo su KIParlaForest.
3. Parser P0, poi P1–P3.
4. Valutazione della pipeline completa.

La parte 2 può partire in parallelo alla parte 1, perché i primi modelli usano solo le forme e le parole gold di KIParlaForest. L'uniformazione delle convenzioni serve prima di combinare i due insiemi di dati o di valutare UPOS e lemmi sul treebank.
