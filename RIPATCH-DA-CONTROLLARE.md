# Patch rifatte: cosa resta da controllare a mano

Rigenerazione del 28 novembre 2026: patch rifatte da `main`, dopo aver riallineato ai `token_id` di `main` i CSV con numerazione diversa.
Controlli superati: Begin/End, un parlante per unità, tempi uguali a `main`, nessun testo sull'unità sbagliata, `token_id` unici, tempi di eaf e tsv uguali, validazione CSVW.

Le voci qui sotto **non** dipendono dalla numerazione: richiedono di guardare la trascrizione. Si correggono nel CSV (poi si rigenera la patch).

## 1. Parentesi non bilanciate (nuove rispetto a `main`)

Finché non sono chiuse, la colonna corrispondente non viene ricalcolata.

| Conversazione | Unità | Segni | Testo |
|---|---|---|---|
| BOA1009 | 41 | `[]` | `[>sì sì< i]nfatti comunque un po' di m[ateriale usato] quello [del] corso di didattica dell' italiano [elledue` |
| BOA1009 | 115 | `[]` | `mh] mh` |
| BOA1009 | 166 | `[]` | `mh°] mh` |
| BOA1015 | 24 | `[]` | `quindi in totale quanti incontri quante [lezioni` |
| BOA1015 | 176 | `[]` | `però lo ve~ lo deve valutare poi in base al contesto al[la comunicazione` |
| BOA3004 | 266 | `[]` | `[avoglia` |
| BOA3004 | 333 | `[]` | `[don't worry. be [happy]` |
| BOA3017 | 474 | `[]` | `(mangiato) un bel [po' eh` |
| BOA3017 | 577 | `[]` | `xx x[x` |
| BOA3017 | 733 | `()` | `xx)` |
| BOA3017 | 1104 | `[]` | `xx xxx xxx xx [xxxxxxxxxx xx` |
| BOD1011 | 515 | `[]` | `[o anche gli] uomini possono mettere gli orecchini per]` |
| PBB004 | 109 | `[]` | `[ah c' entra (.) c' entra` |
| PBB004 | 143 | `[]` | `[beh va oh (.) punti di vista io non m:h` |
| PBB004 | 203 | `[]` | `[beh (.) ma: [(è) l' id]ea gina ma` |
| PBB004 | 382 | `[]` | `[sì (.) >sì sì sì<` |
| PBB004 | 479 | `[]` | `[sì (.) sì sì` |
| PBB004 | 565 | `[]` | `io sto parlando d[ell' emilia romagna (.) le città qua attorno` |
| PBB004 | 656 | `[]` | `[io (.) aiuto infermiera` |
| PBB004 | 712 | `[]` | `[>noi dobbiam< (.) prendere tutto` |
| PBB004 | 745 | `[]` | `[avoglia (.) sì eh` |
| PBB004 | 1115 | `[]` | `[poi dopo (.) credo che sia chiuso anche quello >adesso gi[usto<]` |

## 2. Annotazioni di posizione incoerenti con la parola

Posizioni oltre la fine della forma, o prolungamenti che non corrispondono ai `:` dello `span`. Di solito la forma è stata corretta a mano, quindi le posizioni vanno riassegnate.

| Conversazione | token_id | `span` | Problema | Valore |
|---|---|---|---|---|
| BOA1001 | 606-3 | `favaro` | guesses oltre la forma `favaro` | `6-7(0)` |
| BOA1001 | 606-4 | `(g~)` | overlaps oltre la forma `g~` | `2-3(162)` |
| BOA1004 | 73-3 | `rispetto` | overlaps oltre la forma `rispetto` | `8-9(24)` |
| BOA1009 | 156-4 | `co:ntatto` | overlaps oltre la forma `contatto` | `0-2(82),5-10(83)` |
| BOA1011 | 113-4 | `[xx` | overlaps oltre la forma `x` | `0-2(40)` |
| BOA1015 | 147-0 | `a` | overlaps oltre la forma `a` | `0-2(67)` |
| BOA3001 | 1385-18 | `le~::` | prolongations incoerente | `_` |
| BOA3001 | 1432-1 | `>lui<` | pace oltre la forma `lui` | `Fast=0-4(0)` |
| BOA3001 | 1579-8 | `abbron~<` | pace oltre la forma `abbron~` | `Fast=0-10(0)` |
| BOA3017 | 1042-2 | `parlan` | overlaps oltre la forma `parla` | `0-6(295)` |
| BOA3017 | 271-4 | `>cioè<` | overlaps oltre la forma `cioè` | `0-7(61)` |
| BOA3017 | 271-4 | `>cioè<` | pace oltre la forma `cioè` | `Fast=0-7(0)` |
| BOA3017 | 483-3 | `(torniamo)` | guesses oltre la forma `tornamo` | `0-8(0)` |
| BOA3017 | 620-0 | `[perché` | overlaps oltre la forma `io` | `0-6(164)` |
| BOA3017 | 620-1 | `xxx]` | overlaps oltre la forma `ti` | `0-3(164)` |
| BOA3017 | 647-9 | `(uovo)` | guesses oltre la forma `ovo` | `0-4(0)` |
| BOA3017 | 679-0 | `>pensavo<` | pace oltre la forma `pensavo` | `Fast=0-10(0)` |
| BOA3017 | 773-2 | `(e]ssere)` | guesses oltre la forma `esse` | `0-6(0)` |
| BOA3017 | 774-5 | `(essere)` | guesses oltre la forma `esse` | `0-6(0)` |
| BOA3017 | 798-5 | `(stiamo)` | guesses oltre la forma `stamo` | `0-6(2)` |
| BOA3018 | 437-2 | `lo<` | pace oltre la forma `lo` | `Fast=0-6(0)` |
| BOA3021 | 455-1 | `parland[do]` | overlaps oltre la forma `parlando` | `7-9(122)` |
| BOC1005 | 433-7 | `verbalizzerà::` | overlaps oltre la forma `verbalizzerà` | `12-17(90)` |
| BOD2007 | 113-0 | `[xxx]` | overlaps oltre la forma `x` | `0-3(19)` |
| BOD2007 | 17-3 | `grande::[o:]` | overlaps oltre la forma `grande` | `6-7(1)` |
| BOD2007 | 227-6 | `[xxx]` | overlaps oltre la forma `x` | `0-3(55)` |
| BOD2007 | 305-2 | `[xxx]` | overlaps oltre la forma `x` | `0-3(80)` |
| BOD2007 | 316-0 | `[xxx]` | overlaps oltre la forma `x` | `0-3(87)` |
| BOD2007 | 347-24 | `[xxx` | overlaps oltre la forma `x` | `0-3(94)` |
| BOD2007 | 377-8 | `[xxx]` | overlaps oltre la forma `x` | `0-3(99)` |
| BOD2007 | 384-3 | `[xx]` | overlaps oltre la forma `x` | `0-2(104)` |
| BOD2007 | 396-0 | `[xxx]` | overlaps oltre la forma `x` | `0-3(109)` |
| BOD2007 | 461-0 | `[xxx]` | overlaps oltre la forma `x` | `0-3(135)` |
| BOD2007 | 494-2 | `[xxx]` | overlaps oltre la forma `x` | `0-3(142)` |
| BOD2007 | 552-0 | `[xxx]` | overlaps oltre la forma `x` | `0-3(160)` |
| BOD2007 | 581-0 | `[xxx]` | overlaps oltre la forma `x` | `0-3(164)` |
| BOD2009 | 189-4 | `ca[xx]` | overlaps oltre la forma `cax` | `2-4(62)` |
| BOD2009 | 288-16 | `risentono°[é` | overlaps oltre la forma `risentono` | `9-10(91)` |
| KPC001 | 149-0 | `#[>infatti<` | overlaps oltre la forma `infatti` | `1-8(33)` |
| KPC001 | 149-0 | `#[>infatti<` | pace oltre la forma `infatti` | `Fast=1-8(0)` |
| KPC001 | 215-0 | `[#ma` | overlaps oltre la forma `ma` | `0-3(57)` |
| KPC001 | 398-0 | `#[comunque` | overlaps oltre la forma `comunque` | `1-9(131)` |
| KPC001 | 686-0 | `#co(sa)` | guesses oltre la forma `cosa` | `3-5(0)` |
| KPC001 | 75-0 | `#>co` | pace oltre la forma `co` | `Fast=1-3(0)` |
| KPC004 | 220-4 | `xx]` | overlaps oltre la forma `x` | `0-2(39)` |
| KPC004 | 289-0 | `xx[xx]` | overlaps oltre la forma `x` | `2-4(57)` |
| KPC004 | 320-10 | `xx]` | overlaps oltre la forma `x` | `0-2(62)` |
| KPC004 | 328-2 | `xxxx]` | overlaps oltre la forma `x` | `0-4(66)` |
| KPC004 | 330-0 | `[xxx]` | overlaps oltre la forma `x` | `0-3(67)` |
| KPC004 | 535-2 | `xx]` | overlaps oltre la forma `x` | `0-2(106)` |
| KPC004 | 541-4 | `xx` | pace oltre la forma `x` | `Fast=0-2(0)` |
| KPC004 | 632-0 | `[xxxx]` | overlaps oltre la forma `x` | `0-4(125)` |
| KPC004 | 648-0 | `[xx` | overlaps oltre la forma `x` | `0-2(127)` |
| KPC004 | 718-5 | `[xx]` | overlaps oltre la forma `x` | `0-2(140)` |
| KPC004 | 719-2 | `xx]` | overlaps oltre la forma `x` | `0-2(140)` |
| KPC008 | 473-0 | `s~:` | prolongations incoerente | `_` |
| PBB004 | 109-1 | `c'` | overlaps oltre la forma `c'` | `0-6(53)` |
| PBB004 | 528-3 | `°vabbè°]` | overlaps oltre la forma `eh` | `0-5(154)` |
| TOA3006 | 100-3 | `xx` | overlaps oltre la forma `x` | `0-2(56)` |
| TOA3006 | 100-4 | `xx` | overlaps oltre la forma `x` | `0-2(56)` |
| TOA3006 | 107-0 | `[xx]` | overlaps oltre la forma `x` | `0-2(60)` |
| TOA3006 | 140-2 | `xxx` | overlaps oltre la forma `x` | `0-3(77)` |
| TOA3006 | 189-0 | `[xxx` | overlaps oltre la forma `x` | `0-3(95)` |
| TOA3006 | 204-4 | `[xxxxx` | overlaps oltre la forma `x` | `0-5(102)` |
| TOA3006 | 23-0 | `[xx` | overlaps oltre la forma `x` | `0-2(10)` |
| TOA3006 | 332-5 | `xxx]` | overlaps oltre la forma `x` | `0-3(157)` |
| TOA3006 | 61-1 | `xxx]` | overlaps oltre la forma `x` | `0-3(35)` |
| TOA3006 | 87-0 | `[xxxx]` | overlaps oltre la forma `x` | `0-4(49)` |
| TOA3008 | 714-6 | `xxismi:],` | overlaps oltre la forma `xismi` | `0-6(146)` |
| TOA3008 | 960-1 | `xxcci` | overlaps oltre la forma `xcci` | `0-5(221)` |
| TOA3008 | 961-1 | `xxcci].` | overlaps oltre la forma `xcci` | `0-5(221)` |
| TOC1006 | 100-12 | `>cioè<` | pace oltre la forma `cioè` | `Fast=0-12(0)` |
| TOD1005bis | 294-2 | `=amo` | prolongations incoerente | `4x1` |
| TOD1005bis | 908-0 | `<continua>` | pace oltre la forma `continua` | `Slow=0-11(0)` |
| TOD1005bis | 945-8 | `<safaritico>,` | pace oltre la forma `safaitico` | `Slow=0-10(0)` |

## 3. Sovrapposizioni non ricalcolate

Il numero di parentesi `[ ]` dell'unità è cambiato rispetto a `main`: i numeri di sovrapposizione vanno riassegnati.

| Conversazione | Unità | Dettaglio | Testo |
|---|---|---|---|
| BOA1004 | 73 | 0 parentesi, 1 numeri su main | `sarà comunque ridotta rispetto a quel quel programma.` |
| BOA1009 | 157 | 0 parentesi, 1 numeri su main | `cienneerre` |
| BOA1009 | 156 | 1 parentesi, 2 numeri su main | `[e: volevo anche mettermi in] co:ntatto sia con il cienneerre che con l' istituto statale sordi che (.) se non lo chiudono a breve perché purtroppo sono un po'` |
| BOA1015 | 147 | 2 parentesi, 3 numeri su main | `a e quindi lei fa una specie di interprete [anche e] prima ovviamente n~ non avv[eniva],` |
| BOA3001 | 743 | 4 parentesi, 3 numeri su main | `[in bi]blioteca ci son tutti in biblioteca. in bi[blioteca possiamo beccare] (.) [tu~ tutti]. (.) andrea. (.) matteo [(.)] la marta` |
| BOA3004 | 100 | 0 parentesi, 1 numeri su main | `in belmeloro otto` |
| BOA3004 | 525 | 0 parentesi, 1 numeri su main | `((ride))` |
| BOA3017 | 572 | 1 parentesi, 0 numeri su main | `che sarebbe la tedesca di [PLACE_NAME]` |
| BOA3017 | 585 | 2 parentesi, 1 numeri su main | `c' è anche la canzone di jason derulo che si chiama [PERSON_NAME] [x]` |
| BOA3017 | 733 | 0 parentesi, 1 numeri su main | `xx)` |
| BOC1001 | 91 | 1 parentesi, 0 numeri su main | `<evangeliario> [(.)] evangeliario.` |
| BOC1001 | 148 | 1 parentesi, 0 numeri su main | `avviamento delle tirature e anche del numero dei titoli rispetto [(.)] all' età nonantolana no?` |
| BOC1001 | 150 | 1 parentesi, 0 numeri su main | `e::hm e quindi xxxxxxx molto presto a, [(.)] a raggiungere dimensioni ragguardevoli no?` |
| BOC1001 | 176 | 1 parentesi, 0 numeri su main | `xx proprio c' è una norma che prevedeva appunto (.) la la [(.)] compilazione` |
| BOC1005 | 389 | 4 parentesi, 1 numeri su main | `[avvi]ene poi anche oggi [eh, nel senso che] i laboratori lin[guistici sono] tuttora:: (.) [quindi passi da una di]mensione magari di lavoro più di (.) di gruppo o anche ad una dimensione di (.) possibilità di lavoro più individuale,` |
| BOC1005 | 433 | 1 parentesi, 2 numeri su main | `[e:]: relativa al suo esame poi lei verbalizzerà:: l' esame.` |
| BOD1004 | 3 | 0 parentesi, 1 numeri su main | `((ride)) per tu:tti,` |
| PBB004 | 85 | 0 parentesi, 1 numeri su main | `sì` |
| PBB004 | 116 | 0 parentesi, 1 numeri su main | `no` |
| PBB004 | 431 | 0 parentesi, 1 numeri su main | `che bo'` |
| PBB004 | 1081 | 0 parentesi, 1 numeri su main | `(.)` |

## 4. Token non ricalcolati

In 319 unità il tokenizer non riproduce uno o più token (quasi sempre forma corretta a mano): per quei token le colonne di posizione sono rimaste come le ha lasciate la patch. Sono da guardare solo se compaiono anche nelle tabelle precedenti.

BOA1001 u531, BOA1001 u556, BOA1001 u746, BOA1011 u113, BOA1011 u93, BOA1014 u92, BOA3001 u1385, BOA3001 u1432, BOA3001 u1579, BOA3001 u386, BOA3004 u1188, BOA3004 u299, BOA3004 u333, BOA3010 u523, BOA3010 u531, BOA3015 u151, BOA3016 u21, BOA3017 u1042, BOA3017 u1055, BOA3017 u1057, BOA3017 u1077, BOA3017 u1131, BOA3017 u271, BOA3017 u483, BOA3017 u487, BOA3017 u572, BOA3017 u573, BOA3017 u579, BOA3017 u585, BOA3017 u620, BOA3017 u623, BOA3017 u642, BOA3017 u647, BOA3017 u652, BOA3017 u668, BOA3017 u679, BOA3017 u680, BOA3017 u687, BOA3017 u691, BOA3017 u694, BOA3017 u759, BOA3017 u773, BOA3017 u774, BOA3017 u798, BOA3017 u852, BOA3017 u892, BOA3017 u902, BOA3017 u939, BOA3017 u977, BOA3018 u273, BOA3018 u437, BOA3018 u694, BOA3021 u1570, BOA3021 u1700, BOA3021 u296, BOA3021 u455, BOA3021 u549, BOA3021 u821, BOA3021 u978, BOC1001 u36, BOC1005 u142, BOC1005 u337, BOC1005 u376, BOC1005 u389, BOC1005 u86, BOC1008 u139, BOD1001 u1042, BOD1001 u1066, BOD1001 u1321, BOD1003 u887, BOD1003 u918, BOD1005 u1056, BOD1005 u114, BOD1005 u304, BOD1005 u31, BOD1005 u659, BOD1005 u774, BOD1005 u940, BOD1005 u942, BOD1005 u991, BOD1011 u1241, BOD1011 u1662, BOD1011 u667, BOD1011 u843, BOD2005 u184, BOD2005 u223, BOD2005 u314, BOD2005 u623, BOD2005 u99, BOD2007 u113, BOD2007 u118, BOD2007 u17, BOD2007 u222, BOD2007 u227, BOD2007 u274, BOD2007 u279, BOD2007 u289, BOD2007 u305, BOD2007 u307, BOD2007 u310, BOD2007 u316, BOD2007 u347, BOD2007 u377, BOD2007 u380, BOD2007 u384, BOD2007 u394, BOD2007 u396, BOD2007 u400, BOD2007 u404, BOD2007 u406, BOD2007 u418, BOD2007 u422, BOD2007 u436, BOD2007 u441, BOD2007 u450, BOD2007 u455, BOD2007 u461, BOD2007 u475, BOD2007 u490, BOD2007 u493, BOD2007 u494, BOD2007 u499, BOD2007 u500, BOD2007 u515, BOD2007 u519, BOD2007 u526, BOD2007 u533, BOD2007 u540, BOD2007 u552, BOD2007 u581, BOD2007 u604, BOD2007 u625, BOD2009 u12, BOD2009 u189, BOD2009 u200, BOD2009 u245, BOD2009 u288, BOD2009 u30, BOD2009 u5, BOD2009 u55, BOD2009 u568, BOD2009 u58, BOD2018 u112, BOD2018 u134, BOD2018 u154, BOD2018 u194, BOD2018 u20, BOD2018 u23, BOD2018 u25, BOD2018 u261, BOD2018 u281, BOD2018 u284, BOD2018 u287, BOD2018 u289, BOD2018 u292, BOD2018 u293, BOD2018 u297, BOD2018 u314, BOD2018 u322, BOD2018 u333, BOD2018 u349, BOD2018 u355, BOD2018 u357, BOD2018 u361, BOD2018 u365, BOD2018 u372, BOD2018 u68, BOD2018 u81, BOD2018 u98, KPC001 u536, KPC001 u733, KPC003 u422, KPC004 u128, KPC004 u161, KPC004 u218, KPC004 u220, KPC004 u268, KPC004 u289, KPC004 u320, KPC004 u328, KPC004 u330, KPC004 u534, KPC004 u535, KPC004 u541, KPC004 u618, KPC004 u632, KPC004 u648, KPC004 u678, KPC004 u68, KPC004 u718, KPC004 u719, KPC004 u724, KPC004 u756, KPC008 u43, KPC008 u473, KPC008 u699, KPN014 u143, KPN014 u212, PBB004 u1026, PBB004 u106, PBB004 u1081, PBB004 u1086, PBB004 u143, PBB004 u248, PBB004 u285, PBB004 u528, PBB004 u678, PBB004 u722, PBB004 u741, PBB004 u765, PBB004 u848, PBB004 u890, PBB004 u988, PBC007 u432, PBC007 u541, PBC007 u546, PBC007 u575, PBC007 u654, PBC007 u683, PBC007 u9, TOA1006 u261, TOA3006 u100, TOA3006 u107, TOA3006 u140, TOA3006 u189, TOA3006 u204, TOA3006 u23, TOA3006 u267, TOA3006 u293, TOA3006 u296, TOA3006 u332, TOA3006 u61, TOA3006 u82, TOA3006 u87, TOA3008 u1401, TOA3008 u1641, TOA3008 u1933, TOA3008 u68, TOA3008 u714, TOA3008 u960, TOA3008 u961, TOA3010 u433, TOC1006 u100, TOD1005 u1443, TOD1005 u607, TOD1005 u765, TOD1005 u779, TOD1005 u782, TOD1005bis u1012, TOD1005bis u11, TOD1005bis u1110, TOD1005bis u1141, TOD1005bis u1146, TOD1005bis u17, TOD1005bis u227, TOD1005bis u233, TOD1005bis u240, TOD1005bis u294, TOD1005bis u333, TOD1005bis u336, TOD1005bis u364, TOD1005bis u436, TOD1005bis u516, TOD1005bis u518, TOD1005bis u571, TOD1005bis u662, TOD1005bis u680, TOD1005bis u722, TOD1005bis u727, TOD1005bis u762, TOD1005bis u795, TOD1005bis u797, TOD1005bis u798, TOD1005bis u829, TOD1005bis u831, TOD1005bis u832, TOD1005bis u906, TOD1005bis u908, TOD1005bis u936, TOD1005bis u945, TOD1005bis u985, TOD1005bis u988, TOD1005bis u994, TOD1008 u1483, TOD1008 u619, TOD1016 u1000, TOD1016 u1027, TOD1016 u1029, TOD1016 u1050, TOD1016 u1128, TOD1016 u1232, TOD1016 u1251, TOD1016 u1293, TOD1016 u1324, TOD1016 u1353, TOD1016 u1369, TOD1016 u1380, TOD1016 u1402, TOD1016 u1411, TOD1016 u26, TOD1016 u27, TOD1016 u418, TOD1016 u426, TOD1016 u427, TOD1016 u467, TOD1016 u570, TOD1016 u571, TOD1016 u589, TOD1016 u656, TOD1016 u657, TOD1016 u719, TOD1016 u727, TOD1016 u748, TOD1016 u757, TOD1016 u761, TOD1016 u780, TOD1016 u877, TOD1016 u901, TOD1016 u908

## 5. Unità presenti su `main` ma non nel CSV (quindi eliminate)

Confermare che l'eliminazione sia voluta: si perdono anche i loro tempi.

| Conversazione | Unità | Testo su main | Tempi |
|---|---|---|---|
| BOA1009 | 18 | `[pe:r],` | Begin=51.92 End=52.366 |
| BOA3017 | 303 | `((ride))` | Begin=463.479 End=464.389 |
| BOA3017 | 304 | `m:h` | Begin=467.349 End=468.149 |
| BOA3017 | 554 | `oh` | Begin=806.834 End=807.904 |
| BOA3017 | 684 | `xxxxxxx?` | Begin=1053.033 End=1054.503 |
| BOA3017 | 712 | `m:h` | Begin=1131.819 End=1132.555 |
| BOA3017 | 855 | `almeno è gratis` | Begin=1324.499 End=1325.457 |
| BOA3017 | 932 | `eh` | Begin=1443.439 End=1443.981 |
| BOA3017 | 982 | `mh` | Begin=1559.152 End=1559.81 |
| BOA3017 | 1102 | `è uno` | Begin=1718.327 End=1718.968 |
| BOA3017 | 1166 | `[ah]` | Begin=1814.296 End=1814.646 |
| BOA3017 | 1167 | `mh` | Begin=1815.404 End=1815.621 |
| TOD1002 | 1554 | `ti` | Begin=4691.238 End=4691.668 |
| TOD1005bis | 228 | `pe:o.` | Begin=530.532 End=531.111 |
| TOD1005bis | 332 | `~ntonovantadue` | Begin=812.187 End=813.329 |
| TOD1005bis | 334 | `dieci,` | Begin=816.48 End=816.91 |
| TOD1005bis | 989 | `°ta::°` | Begin=2527.556 End=2527.962 |
| PBB004 | 132 | `>prima si u~ si<` | Begin=237.255 End=238.145 |
| PBB004 | 681 | `m::h` | Begin=1288.995 End=1289.814 |
| PBB004 | 1079 | `che poi` | Begin=2041.443 End=2041.805 |
| PBB004 | 1140 | `evitare è meglio che::` | Begin=2137.366 End=2139.037 |

## 6. Altro

* Righe del CSV con `span` = `[]` (senza parola): BOD2007 222-17, BOD2007 274-27, BOD2007 394-18, BOD2007 515-24, BOD2007 519-23.
* BOA1009, unità 115 e 166: il CSV ha `mh] mh` (parentesi chiusa prima di essere aperta); è anche nella tabella 1.
* I recap delle singole conversazioni in `patches/` contengono altre voci `[ ]` (per esempio lemma e UPOS da rivedere).
