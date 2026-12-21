#!/bin/bash
export SMOKE=$PWD/smoke
one(){ r=$(timeout 60 python3 smoke/run.py "$1" 2>&1); x=$(echo "$r" | grep -a "^RESULT|" | tail -1); echo "RES|$1|${x:-RESULT|CRASH $(echo "$r" | grep -a PRESS | tail -1) $(echo "$r" | grep -vaE 'PRESS|0x' | tail -4 | tr '\n' ' ' | cut -c1-300)}"; }
export -f one
ls smoke/old/*.py smoke/new/*.py | xargs -P 4 -I{} bash -c 'one {}'
