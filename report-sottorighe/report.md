# Sottorighe da uniformare

Generato da `src/report_sottorighe.py`. Convenzione: le sottorighe **conservano la grafia**.

- Clitici: le parti concatenate danno la forma (`farcela` → `far+ce+la`).
- Raddoppiamento: la consonante in più non va in nessuna parte (`fammi` → `fa+mi`).
- Preposizione + articolo: ogni forma ha sempre la stessa divisione. Il riferimento è quella prevalente.

Forme composte controllate: 10179. Da controllare: 50. Elenco con riga, contesto e lemma: [occorrenze.csv](occorrenze.csv).

Le proposte sono generate da regole e **vanno controllate**. Si confrontano solo le forme, senza distinguere maiuscole e tipo di apostrofo; lemma e UPOS delle sottorighe non sono controllati. Una divisione conforme alla regola può comunque essere sbagliata.

| Categoria | Occorrenze |
|---|---|
| A - correzione proposta | 25 |
| B - da decidere a mano | 4 |
| C - preposizione articolata non prevalente | 13 |
| D - forma troncata | 8 |

## A - correzione proposta

| Forma | Annotato | Proposta | Occorrenze | File |
|---|---|---|---|---|
| `dammela` | `da+mme+la` | `da+me+la` | 1 | BOA3004 |
| `dammi` | `dam+mi` | `da+mi` | 4 | KPC003, TOA3008 |
| `dillo` | `di+llo` | `di+lo` | 1 | TOD1005bis |
| `dimmelo` | `dim+me+lo` | `di+me+lo` | 1 | TOA3008 |
| `dimmi` | `di+mmi` | `di+mi` | 2 | BOA3004 |
| `dimmi` | `dire+mi` | `di+mi` | 1 | TOD1005 |
| `falla` | `fal+la` | `fa+la` | 1 | TOA3008 |
| `fallo` | `fal+lo` | `fa+lo` | 2 | TOA3008 |
| `farcela` | `fare+ci+la` | `far+ce+la` | 1 | TOD1005 |
| `fatte` | `fat+te` | `fa+te` | 1 | BOA3017 |
| `fattelo` | `fat+te+lo` | `fa+te+lo` | 1 | KPC003 |
| `fatti` | `fat+ti` | `fa+ti` | 1 | TOA3008 |
| `gielo` | `glie+lo` | `gie+lo` | 1 | BOA3021 |
| `gliele` | `gli+le` | `glie+le` | 1 | KPC004 |
| `glielo` | `gli+lo` | `glie+lo` | 3 | BOA1005, BOA1007, TOA1006 |
| `mammete` | `mamm+te` | `mamme+te` | 1 | BOA3004 |
| `prenderesela` | `prender+se+la` | `prendere+se+la` | 1 | TOA3008 |
| `vatti` | `va+tti` | `va+ti` | 1 | BOA3004 |

## B - da decidere a mano

| Forma | Annotato | Proposta | Occorrenze | File |
|---|---|---|---|---|
| `chiederglielo` | `chiederglie+lo` |  | 1 | BOA3001 |
| `chiediglielo` | `chiediglie+lo` |  | 2 | BOA3001 |
| `don't` | `do+n't` |  | 1 | BOA3004 |

## C - preposizione articolata non prevalente

| Forma | Annotato | Proposta | Occorrenze | File |
|---|---|---|---|---|
| `ai` | `ai+i` | `a+i` | 1 | PBC007 |
| `all'` | `a+la` | `a+l'` | 1 | BOC1005 |
| `coll'` | `con+l'` | `co+ll'` | 1 | KPC004 |
| `dal` | `da+l` | `da+il` | 2 | BOA1010, TOD1005bis |
| `degli` | `de+gli` | `di+gli` | 2 | KPN014, TOD1005bis |
| `del` | `de+lo` | `di+il` | 1 | TOD1005bis |
| `del` | `di+i` | `di+il` | 1 | TOD1005bis |
| `dell'` | `de+l'` | `di+l'` | 1 | TOD1016 |
| `delle` | `de+le` | `di+le` | 2 | BOA3018, BOD1004 |
| `nella` | `in+il` | `in+la` | 1 | BOA1009 |

## D - forma troncata

| Forma | Annotato | Proposta | Occorrenze | File |
|---|---|---|---|---|
| `abbracciar~` | `abbracciar+si` |  | 1 | BOD2009 |
| `all~` | `a+l~` |  | 1 | BOA1012 |
| `dal~` | `da+il` |  | 1 | BOD1001 |
| `dei~` | `di+i` |  | 1 | BOD1001 |
| `del` | `di+l~` |  | 1 | BOA1002 |
| `delle~` | `di+le` |  | 1 | TOD1005 |
| `dell~` | `di+l~` |  | 1 | BOA1001 |
| `nel~` | `in+le` |  | 1 | TOD1002 |

## Tabella di riferimento: preposizioni articolate

Divisione prevalente di ogni forma (troncamenti esclusi). Va controllata anche quando non ci sono varianti.

| Forma | Divisione prevalente | Occorrenze | Varianti |
|---|---|---|---|
| `agli` | `a+gli` | 55 |  |
| `ai` | `a+i` | 125 | `ai+i` 1 |
| `al` | `a+il` | 654 |  |
| `all'` | `a+l'` | 345 | `a+la` 1 |
| `alla` | `a+la` | 542 |  |
| `alle` | `a+le` | 196 |  |
| `allo` | `a+lo` | 48 |  |
| `coi` | `con+i` | 42 |  |
| `col` | `con+il` | 117 |  |
| `coll'` | `co+ll'` | 1 | `con+l'` 1 |
| `dagli` | `da+gli` | 15 |  |
| `dai` | `da+i` | 92 |  |
| `dal` | `da+il` | 279 | `da+l` 2 |
| `dall'` | `da+l'` | 101 |  |
| `dalla` | `da+la` | 156 |  |
| `dalle` | `da+le` | 58 |  |
| `dallo` | `da+lo` | 11 |  |
| `de'` | `di+i` | 1 |  |
| `degli` | `di+gli` | 204 | `de+gli` 2 |
| `dei` | `di+i` | 581 |  |
| `del` | `di+il` | 1072 | `di+l~` 1, `di+i` 1, `de+lo` 1 |
| `dell'` | `di+l'` | 425 | `de+l'` 1 |
| `della` | `di+la` | 853 |  |
| `delle` | `di+le` | 568 | `de+le` 2 |
| `dello` | `di+lo` | 51 |  |
| `delo` | `de+lo` | 1 |  |
| `ne` | `in+il` | 1 |  |
| `negli` | `in+gli` | 49 |  |
| `nei` | `in+i` | 124 |  |
| `nel` | `in+il` | 753 |  |
| `nell` | `in+le` | 1 |  |
| `nell'` | `in+l'` | 130 |  |
| `nella` | `in+la` | 342 | `in+il` 1 |
| `nelle` | `in+le` | 129 |  |
| `nello` | `in+lo` | 40 |  |
| `sugli` | `su+gli` | 21 |  |
| `sui` | `su+i` | 66 |  |
| `sul` | `su+il` | 169 |  |
| `sull` | `su+l` | 1 |  |
| `sull'` | `su+l'` | 39 |  |
| `sulla` | `su+la` | 186 |  |
| `sulle` | `su+le` | 47 |  |
| `sullo` | `su+lo` | 7 |  |
