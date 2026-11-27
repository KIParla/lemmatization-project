# Confronto delle unità tra `wip/` e modulo KIP

Generato da `src/confronto_unita.py` (sola lettura). Riferimento: il TSV precedente al commit della patch di trascrizione. «Ora» è il file TSV presente nella copia locale del modulo.

L'abbinamento è **automatico**, per speaker e testo, entro 20 posizioni. Va controllato, in particolare per le righe ambigue e quelle con testo modificato. Per le righe di `wip/` senza `tu_id`, l'unità viene dal prefisso del `token_id` e lo speaker dall'unità (solo in memoria). Con testi identici dello stesso speaker si preferisce lo stesso `tu_id`, poi il più vicino.

| Conversazione | Unità wip | Unità originali | Stesso ID | ID diverso | ID diverso, ambigue | Speaker diverso | Senza abbinamento (wip / originale) |
|---|---|---|---|---|---|---|---|
| BOA3018 | 803 | 803 | 797 | 6 | 4 | 0 | 0 / 0 |
| BOA3021 | 2094 | 2094 | 2060 | 33 | 8 | 1 | 0 / 0 |
| TOA1006 | 1120 | 1120 | 1046 | 74 | 18 | 0 | 0 / 0 |
| TOC1006 | 171 | 171 | 169 | 2 | 1 | 0 | 0 / 0 |

## Colonne dei CSV

- `tu_wip` → `tu_originale`: la corrispondenza proposta.
- `originale_con_id_wip`: che cosa c'era in origine sotto il numero usato in `wip/`.
- `ora_id_wip`, `ora_id_originale`: che cosa contiene oggi il modulo ai due ID.
- `begin`, `end`: tempi dell'unità originale abbinata.
- `modulo`: `coerente` se oggi l'unità originale contiene il testo di `wip/` con il suo speaker. `da correggere` comprende anche differenze di sole singole parole.

## BOA3018

[BOA3018.csv](BOA3018.csv)

- Scambi chiusi tra ID (numero di unità coinvolte → quanti): 2 → 3. Catene non chiuse: 0.
- Spostamento `tu_originale − tu_wip`: -1 (3), +1 (3).
- Differenza tra l'inizio dell'unità abbinata e di quella che in origine aveva l'ID di `wip/`: massimo 0.000 s (6 unità confrontate).
- Unità del modulo con più speaker, ora: 3.
- Stato del modulo (testo e speaker, ignorando punteggiatura, maiuscole e divisioni tra parole): coerente 797, da correggere 6.

### Unità con ID diverso o speaker diverso

| tu wip | tu originale | Speaker | Testo in wip | Ora nel modulo, all'ID di wip | Ambigua con |
|---|---|---|---|---|---|
| 147 | 148 | BO145 | vabbè cioè | BO139+BO145: vabbè cioè |  |
| 148 | 147 | BO139 | mh | BO145: mh | 143 156 |
| 197 | 198 | BO145 | ((ride)) | BO139: ((ride)) | 209 |
| 198 | 197 | BO139 | mh mh | BO139+BO145: mh mh | 178 193 |
| 684 | 685 | BO145 | ((ride)) | BO139: ((ride)) | 688 |
| 685 | 684 | BO139 | stream of consciousnes | BO139+BO145: stream of consciousnes |  |

## BOA3021

[BOA3021.csv](BOA3021.csv)

- Scambi chiusi tra ID (numero di unità coinvolte → quanti): 2 → 14, 3 → 2. Catene non chiuse: 0.
- Spostamento `tu_originale − tu_wip`: -2 (2), -1 (16), +1 (11), +2 (4).
- Differenza tra l'inizio dell'unità abbinata e di quella che in origine aveva l'ID di `wip/`: massimo 0.000 s (33 unità confrontate).
- Unità del modulo con più speaker, ora: 15.
- Stato del modulo (testo e speaker, ignorando punteggiatura, maiuscole e divisioni tra parole): coerente 2060, da correggere 34.

### Unità con ID diverso o speaker diverso

| tu wip | tu originale | Speaker | Testo in wip | Ora nel modulo, all'ID di wip | Ambigua con |
|---|---|---|---|---|---|
| 359 | 360 | BO155 | ((ride)) | BO156: ((ride)) | 349 |
| 360 | 359 | BO156 | è lombarda | BO155+BO156: è lombarda |  |
| 545 | 546 | BO158 | x | BO157: x |  |
| 546 | 545 | BO157 | non in diagonale ((ride)) | BO157+BO158: non in diagonale ((ride)) |  |
| 922 | 923 | BO158 | ((ride)) | BO156: ((ride)) |  |
| 923 | 922 | BO156 | da questa tempesta ((ridendo)) | BO156+BO158: da questa tempesta ((ridendo)) |  |
| 1231 | 1232 | BO158 | x veramente | BO157+BO158: x veramente |  |
| 1232 | 1231 | BO157 | ((ride)) | BO158: ((ride)) | 1215 1219 1234 1252 |
| 1283 | 1285 | BO158 | x cazzi suoi | BO156+BO158: x cazzi suoi |  |
| 1284 | 1283 | BO156 | io | BO157: io |  |
| 1285 | 1284 | BO157 | però anche lui prende gli appunti al computer | BO157+BO158: però anche lui prende gli appunti al computer |  |
| 1452 | 1454 | BO155 | sì | BO156: sì |  |
| 1453 | 1452 | BO156 | beh però | BO157: beh però |  |
| 1454 | 1453 | BO157 | non sono libri di ingegneria | BO155+BO157: non sono libri di ingegneria |  |
| 1459 | 1461 | BO155 | vabbè prova (.) o un saggio | BO155+BO156: vabbè prova (.) o un saggio |  |
| 1461 | 1459 | BO156 | ma anche gli articoli | BO155: ma anche gli articoli |  |
| 1474 | 1476 | BO155 | sì basta che li metti dentro | BO155+BO156: sì basta che li metti dentro |  |
| 1476 | 1474 | BO156 | eh sì | BO155: eh sì |  |
| 1698 | 1699 | BO158 | bravo coglione usa la testa per suonare | BO157+BO158: bravo coglione usa la testa per suonare |  |
| 1699 | 1698 | BO157 | ((ride)) | BO158: ((ride)) | 1691 1694 1709 1714 |
| 1709 | 1710 | BO158 | xxx | BO157: xxx |  |
| 1710 | 1709 | BO157 | ((ride)) | BO158: ((ride)) | 1691 1694 1698 1714 1721 |
| 1744 | 1745 | BO158 | sì praticamente sì | BO157+BO158: sì praticamente sì |  |
| 1745 | 1744 | BO157 | ((ride)) | BO158: ((ride)) | 1734 1739 1761 |
| 1788 | 1789 | BO155 | mi ricordo (.) ho rimosso questo ricordo forse per protegger… | BO155+BO158: mi ricordo (.) ho rimosso questo ricordo forse … |  |
| 1789 | 1788 | BO158 | a suonare | BO155: a suonare |  |
| 1841 | 1842 | BO155 | che è come prendere cinquantamila malattie in un in un secon… | BO155+BO157: che è come prendere cinquantamila malattie in u… |  |
| 1842 | 1841 | BO157 | ((ride)) | BO155: ((ride)) | 1831 1837 1844 1856 |
| 1874 | 1875 | BO158 ≠ BO157 | ((ride)) | BO156: ((ride)) | 1872 1876 1880 1887 |
| 1875 | 1874 | BO156 | un omone | BO156+BO157: un omone |  |
| 1923 | 1924 | BO158 | ((ride)) | BO157: ((ride)) | 1904 |
| 1924 | 1923 | BO157 | sintetizzatori | BO158: sintetizzatori |  |
| 1952 | 1953 | BO155 | ((ride)) | BO157: ((ride)) | 1942 1948 1959 |
| 1953 | 1952 | BO157 | e non riesco a sollevarti | BO155+BO157: e non riesco a sollevarti |  |

## TOA1006

[TOA1006.csv](TOA1006.csv)

- Scambi chiusi tra ID (numero di unità coinvolte → quanti): 2 → 37. Catene non chiuse: 0.
- Spostamento `tu_originale − tu_wip`: -1 (37), +1 (37).
- Differenza tra l'inizio dell'unità abbinata e di quella che in origine aveva l'ID di `wip/`: massimo 0.000 s (74 unità confrontate).
- Unità del modulo con più speaker, ora: 32.
- Stato del modulo (testo e speaker, ignorando punteggiatura, maiuscole e divisioni tra parole): coerente 1046, da correggere 74.

### Unità con ID diverso o speaker diverso

| tu wip | tu originale | Speaker | Testo in wip | Ora nel modulo, all'ID di wip | Ambigua con |
|---|---|---|---|---|---|
| 20 | 21 | TO078 | oh meno male | TO074: oh meno male |  |
| 21 | 20 | TO074 | funziona adesso bene la direzione è giusta la vogliamo guard… | TO074+TO078: funziona adesso bene la direzione è giusta la v… |  |
| 107 | 108 | TO078 | certo | TO074: certo | 115 121 |
| 108 | 107 | TO074 | va bene | TO074+TO078: va bene | 120 |
| 230 | 231 | TO078 | sì | TO074: sì |  |
| 231 | 230 | TO074 | prima dell' influenza islamica perché | TO074+TO078: prima dell' influenza islamica perché |  |
| 287 | 288 | TO078 | sì | TO074: sì |  |
| 288 | 287 | TO074 | non è una tesi corta | TO074+TO078: non è una tesi corta |  |
| 305 | 306 | TO078 | okay | TO074: okay | 312 319 |
| 306 | 305 | TO074 | va bene | TO074+TO078: va bene | 313 |
| 313 | 314 | TO078 | va bene allora adesso x un po' sta parte | TO074+TO078: va bene allora adesso x un po' sta parte |  |
| 314 | 313 | TO074 | va bene | TO078: va bene | 305 327 |
| 320 | 321 | TO078 | va bene | TO074: va bene | 307 |
| 321 | 320 | TO074 | e non so se è collegato | TO074+TO078: e non so se è collegato |  |
| 338 | 339 | TO078 | x (.) sì | TO074: x (.) sì |  |
| 339 | 338 | TO074 | al linguaggio alla scrittura noi non abbiamo fretta quindi f… | TO074+TO078: al linguaggio alla scrittura noi non abbiamo fr… |  |
| 340 | 341 | TO078 | come non abbiamo fretta certo che abbiamo fretta | TO074+TO078: come non abbiamo fretta certo che abbiamo frett… |  |
| 341 | 340 | TO074 | va bene | TO078: va bene | 327 |
| 394 | 395 | TO078 | non ha senso x | TO074+TO078: non ha senso x |  |
| 395 | 394 | TO074 | rischiano di saltare | TO078: rischiano di saltare |  |
| 418 | 419 | TO078 | x devo scrivere cinqua~ cinqua~ cinquantami~ no | TO074+TO078: x devo scrivere cinqua~ cinqua~ cinquantami~ no |  |
| 419 | 418 | TO074 | va bene | TO078: va bene | 422 430 |
| 438 | 439 | TO078 | ((ride)) | TO074: ((ride)) |  |
| 439 | 438 | TO074 | in wolof direttam~ | TO074+TO078: in wolof direttam~ |  |
| 487 | 488 | TO078 | non è importante quanto minick | TO074+TO078: non è importante quanto minick |  |
| 488 | 487 | TO074 | va bene eh | TO078: va bene eh |  |
| 493 | 494 | TO078 | inizio a parlare okay | TO074: inizio a parlare okay |  |
| 494 | 493 | TO074 | lo spiega lo spie~ spiega quella cosa là e dicendo che poi | TO074+TO078: lo spiega lo spie~ spiega quella cosa là e dice… |  |
| 502 | 503 | TO078 | no (.) eh | TO074: no (.) eh |  |
| 503 | 502 | TO074 | che ne so freud | TO074+TO078: che ne so freud |  |
| 506 | 507 | TO078 | x | TO074: x |  |
| 507 | 506 | TO074 | tendenzialmente gli altri almeno la prima volta mette il nom… | TO074+TO078: tendenzialmente gli altri almeno la prima volta… |  |
| 544 | 545 | TO078 | mh | TO074: mh | 552 |
| 545 | 544 | TO074 | de~ no io sto solo dicendo che lei può pensarla come vuole p… | TO074+TO078: de~ no io sto solo dicendo che lei può pensarla… |  |
| 548 | 549 | TO078 | eh sì | TO074: eh sì |  |
| 549 | 548 | TO074 | è troppo | TO078: è troppo |  |
| 561 | 562 | TO078 | okay | TO074: okay | 558 569 |
| 562 | 561 | TO074 | che uno sciamano no è uno schizofrenico è uno sciamano | TO074+TO078: che uno sciamano no è uno schizofrenico è uno s… |  |
| 590 | 591 | TO078 | ah okay | TO074: ah okay |  |
| 591 | 590 | TO074 | mh mh | TO078: mh mh |  |
| 593 | 594 | TO078 | va bene | TO074+TO078: va bene |  |
| 594 | 593 | TO074 | perfetto | TO078: perfetto |  |
| 624 | 625 | TO079 | sto sviluppando una tesi su eh | TO074+TO079: sto sviluppando una tesi su eh |  |
| 625 | 624 | TO074 | sì | TO079: sì | 616 627 635 |
| 650 | 651 | TO079 | ma quello che mi interessa è rielaborare il suo pensiero in … | TO074+TO079: ma quello che mi interessa è rielaborare il suo… |  |
| 651 | 650 | TO074 | sì | TO079: sì | 635 |
| 692 | 693 | TO079 | no no questa è una citazione di eh nel s~ | TO074+TO079: no no questa è una citazione di eh nel s~ |  |
| 693 | 692 | TO074 | è una citazione | TO079: è una citazione |  |
| 699 | 700 | TO079 | sì | TO074: sì | 697 708 |
| 700 | 699 | TO074 | che evidentemente è (.) fortemente influenzato | TO074+TO079: che evidentemente è (.) fortemente influenzato |  |
| 717 | 718 | TO079 | mh | TO074: mh | 720 |
| 718 | 717 | TO074 | heidegger | TO079: heidegger |  |
| 719 | 720 | TO079 | mh | TO074: mh | 718 |
| 720 | 719 | TO074 | eh l' uomo che esiste nel e con eh e con il mondo è | TO074+TO079: eh l' uomo che esiste nel e con eh e con il mon… |  |
| 779 | 780 | TO079 | mh mh | TO074: mh mh |  |
| 780 | 779 | TO074 | probabilmente una delle | TO074+TO079: probabilmente una delle |  |
| 857 | 858 | TO079 | che sono stati fatti in fasi di tesi ma anche lavori | TO074+TO079: che sono stati fatti in fasi di tesi ma anche l… |  |
| 858 | 857 | TO074 | sì | TO079: sì | 852 854 870 |
| 901 | 902 | TO079 | mh mh | TO074: mh mh |  |
| 902 | 901 | TO074 | va bene | TO079: va bene | 915 921 |
| 935 | 936 | TO079 | in amb~ ah io mi sto | TO074+TO079: in amb~ ah io mi sto |  |
| 936 | 935 | TO074 | perché | TO079: perché |  |
| 956 | 957 | TO079 | ((ride)) | TO074: ((ride)) |  |
| 957 | 956 | TO074 | no no | TO074+TO079: no no | 951 |
| 989 | 990 | TO079 | volevo capire se però eh aveva un se~ cioè aveva | TO074+TO079: volevo capire se però eh aveva un se~ cioè avev… |  |
| 990 | 989 | TO074 | no ma | TO079: no ma |  |
| 995 | 996 | TO079 | ho avuto questa impressione qua poi | TO074+TO079: ho avuto questa impressione qua poi |  |
| 996 | 995 | TO074 | eh | TO079: eh |  |
| 1002 | 1003 | TO079 | certo | TO074: certo |  |
| 1003 | 1002 | TO074 | del | TO079: del |  |
| 1031 | 1032 | TO079 | vo~ mh | TO074: vo~ mh |  |
| 1032 | 1031 | TO074 | eh ci sta sta cercando di colmarli col~ eh colmare questi ga… | TO074+TO079: eh ci sta sta cercando di colmarli col~ eh colm… |  |
| 1107 | 1108 | TO079 | de martino | TO074+TO079: de martino |  |
| 1108 | 1107 | TO074 | mh | TO079: mh |  |

## TOC1006

[TOC1006.csv](TOC1006.csv)

- Scambi chiusi tra ID (numero di unità coinvolte → quanti): 2 → 1. Catene non chiuse: 0.
- Spostamento `tu_originale − tu_wip`: -1 (1), +1 (1).
- Differenza tra l'inizio dell'unità abbinata e di quella che in origine aveva l'ID di `wip/`: massimo 0.000 s (2 unità confrontate).
- Unità del modulo con più speaker, ora: 0.
- Stato del modulo (testo e speaker, ignorando punteggiatura, maiuscole e divisioni tra parole): coerente 169, da correggere 2.

### Unità con ID diverso o speaker diverso

| tu wip | tu originale | Speaker | Testo in wip | Ora nel modulo, all'ID di wip | Ambigua con |
|---|---|---|---|---|---|
| 14 | 15 | TO022 | xx | TO022: xx | 10 |
| 15 | 14 | TO024 | non mi può parlare della germania dall' alto medioevo a oggi | TO024: non mi può parlare della germania dall' alto medioevo… |  |
