#!/bin/bash
one(){ r=$(timeout 60 python3 smoke/run.py "$1" 2>&1); x=$(echo "$r" | grep -a "^RESULT|" | tail -1); echo "RES|$1|${x:-RESULT|CRASH $(echo "$r" | tail -3 | tr '\n' ' ' | cut -c1-240)}"; }
export -f one
ls smoke/old/*.py smoke/new/*.py | xargs -P 4 -I{} bash -c 'one {}'
