#!/bin/sh
# Runs every check. Exit code 0 only if all of them pass. Needs Python 3 with networkx and python-sat, and optionally a C++ compiler and geng (nauty). About 5 seconds.
# Environment: PYTHON (default python3), GENG (default geng).
cd "$(dirname "$0")" || exit 2
PY=${PYTHON:-python3}; GENG=${GENG:-geng}; bad=0; note=''; mkdir -p logs
run() { name=$1; shift; "$@" > "logs/$name.log" 2>&1; c=$?; cat "logs/$name.log"; echo "== $name: exit $c"; [ $c -eq 0 ] || bad=1; }
run check_identity "$PY" -O check_identity.py
run check_graphs "$PY" -O check_graphs.py data/n9.txt
if command -v "$GENG" > /dev/null 2>&1 && command -v c++ > /dev/null 2>&1; then
  d=$(mktemp -d) && c++ -O2 -std=c++17 -o "$d/ex" extremal.cpp && "$GENG" -q 9 > "$d/a" && "$d/ex" < "$d/a" > "$d/n9" && cmp "$d/n9" data/n9.txt
  c=$?; echo "== all $(wc -l < "$d/a") graphs on 9 vertices, output equal to data/n9.txt: exit $c"; [ $c -eq 0 ] || bad=1; rm -rf "$d"
else echo "== geng or a C++ compiler not found: the run over all graphs on 9 vertices is not repeated; data/n9.txt is its stored output"; note=' (9-vertex search not repeated)'; fi
[ $bad -eq 0 ] && echo "ALL CHECKS PASSED$note" || echo "SOME CHECK FAILED"; exit $bad
