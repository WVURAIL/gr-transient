#!/bin/bash
export SMOKE=$PWD/smoke
one(){ r=$(timeout 60 python3 smoke/run.py "$1" 2>&1); x=$(echo "$r" | grep -a "^RESULT|" | tail -1); echo "RES|$1|${x:-RESULT|CRASH $(echo "$r" | tail -3 | tr '\n' ' ' | cut -c1-240)}"; }
export -f one
ls smoke/old/*.py smoke/new/*.py | xargs -P 4 -I{} bash -c 'one {}'
for d in smoke/qa/*; do (cd $d; for q in qa_*.py; do o=$(timeout 60 python3 $q 2>&1); echo "QA|$d/$q|$(echo "$o" | grep -E "^(OK|FAILED|Ran)" | tr '\n' ' ')$(echo "$o" | grep -E "^[A-Za-z]*Error" | sort -u | head -2 | tr '\n' ' ')"; done); done
