#!/usr/bin/env bash
# Correzione una tantum del modulo KIP (branch dev). NON fa push.
#
# Che cosa fa:
#   1. salva tutte le modifiche non committate del modulo in patches/ (backup);
#   2. scarta quelle di TOC1006 (tsv, eaf, lineari): le altre non vengono toccate;
#   3. per BOA3018, BOA3021, TOA1006, TOC1006 riporta il TSV a prima della patch
#      errata, applica le patch rigenerate da wip/ e fa due commit per conversazione;
#   4. corregge lo speaker di BOC1001 55-9 e TOA3008 936-15 (un commit ciascuno);
#   5. rigenera eaf e file lineari delle sei conversazioni (da controllare e committare).
# sync.py aggiorna anche docs/modules/ROOT/pages/validation*.adoc in ../tools.
#
# Uso, da lemmatization-project/:   bash src/correggi_modulo_kip.sh
# Da eseguire una sola volta.
set -euo pipefail
LP="$(cd "$(dirname "$0")/.." && pwd)"
M="$LP/../moduli/KIP"
T="$LP/../tools"
OUT="$(mktemp -d)"
export PYTHONDONTWRITEBYTECODE=1

[ "$(git -C "$M" branch --show-current)" = dev ] || { echo "il modulo non è su dev"; exit 1; }
[ "$(git -C "$M" rev-parse --short HEAD)" = 9bd637b ] || { echo "dev è cambiato rispetto alla prova: fermo"; exit 1; }
[ -z "$(git -C "$M" diff --cached --name-only)" ] || { echo "ci sono file in stage: fermo"; exit 1; }
BACKUP="$LP/patches/backup-KIP-modifiche-non-committate.patch"
[ ! -e "$BACKUP" ] || { echo "backup già presente: fermo"; exit 1; }
git -C "$M" diff --binary > "$BACKUP"
git -C "$M" apply --reverse --check "$BACKUP"
echo "backup: $BACKUP"
git -C "$M" restore -- eaf/TOC1006.eaf linear-enriched/TOC1006.txt linear-orthographic/TOC1006.txt tsv/TOC1006.vert.tsv

mkdir -p "$OUT"
for p in BOA3018:c548bbe BOA3021:e2be2f0 TOA1006:eca9fc0 TOC1006:3bbff0e; do
  c="${p%:*}"; h="${p#*:}"
  git -C "$M" checkout -q "${h}~1" -- "tsv/$c.vert.tsv"
  "$T/.venv/bin/python" "$T/make_patch.py" "$LP/wip/KIP/$c.csv" "$M/tsv/$c.vert.tsv" "$OUT/$c.vert.tsv.patch" > "$OUT/$c.log"
  grep -m1 'da verificare' "$OUT/$c.vert.tsv.recap.md" | sed 's/.*CSV/  CSV/'
  git -C "$M" apply "$OUT/$c.vert.tsv.patch"
  git -C "$M" add "tsv/$c.vert.tsv"
  git -C "$M" commit -q -m "fix: redo transcription corrections of $c with the original unit numbering" -m "The previous patch wrote the text of some units over other simultaneous units." -m "Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>"
  if [ -f "$OUT/$c.vert.tsv.pos.patch" ]; then
    git -C "$M" apply "$OUT/$c.vert.tsv.pos.patch"; git -C "$M" add "tsv/$c.vert.tsv"
    git -C "$M" commit -q -m "feat(tsv): lemma, upos and syntactic rows for $c" -m "Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>"
  fi
done
# un solo parlante per unità
for p in BOC1001:55-9:BO089:BO088 TOA3008:936-15:TO:TO048; do
  IFS=: read -r c tok old new <<< "$p"
  python3 - "$M/tsv/$c.vert.tsv" "$tok" "$old" "$new" <<'PY'
import sys
p,tok,old,new=sys.argv[1:]
L=open(p,'rb').read().split(b'\n')
m=[i for i,l in enumerate(L) if l.split(b'\t')[0]==tok.encode()]
assert len(m)==1
f=L[m[0]].split(b'\t'); assert f[1]==old.encode(),f[1]; f[1]=new.encode(); L[m[0]]=b'\t'.join(f)
open(p,'wb').write(b'\n'.join(L))
PY
  git -C "$M" add "tsv/$c.vert.tsv"
  git -C "$M" commit -q -m "fix($c): one speaker per unit (token $tok: $old -> $new)" -m "Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>"
done
for c in BOA3018 BOA3021 TOA1006 TOC1006 BOC1001 TOA3008; do
  if (cd "$T" && .venv/bin/python sync.py --from-vert "$M/tsv/$c.vert.tsv" --audio-ext mp3 > "$OUT/$c.sync.log" 2>&1); then echo "  sync $c ok"; else echo "  sync $c FALLITO"; tail -5 "$OUT/$c.sync.log"; fi
done
git -C "$M" status --short
echo "Patch e riepiloghi: $OUT"
echo "Controlla il diff, poi committa solo eaf/ e linear-*/ delle sei conversazioni. Non fare push prima del controllo."
