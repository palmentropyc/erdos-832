#!/bin/sh
# Reproduces the checks. Needs Python 3.8 or later, standard library only. Exits non-zero on the first failure.
set -e
cd "$(dirname "$0")"
mkdir -p logs
ulimit -t 600   # processor time limit in seconds for every program
PY=${PYTHON:-python3}
for f in check_inequalities check_few_vertices check_constructions check_threshold check_explicit; do
  $PY $f.py > logs/$f.log 2>&1 || { cat logs/$f.log; exit 1; }
  cat logs/$f.log
  grep -q "^$f: OK" logs/$f.log
done
echo ALL OK
