#!/bin/bash
export SMOKE=$PWD/smoke
one(){ t=$(echo $1 | tr / _); r=/tmp/o_$t; KIND=legacy timeout 90 python3 smoke/run.py "$1" > $r 2>&1; echo "RES|$1|$(grep -a '^RESULT|' $r | tail -1)"; grep -aE '^(SET|SIM|VAR)' $r | sed "s|^|RES\|$1\||"; grep -aq '^RESULT|' $r || tail -5 $r | sed "s|^|RES\|$1\|LOG |"; }
export -f one
ls smoke/out/*.py smoke/ref/*.py | xargs -P 4 -I{} bash -c 'one {}'
