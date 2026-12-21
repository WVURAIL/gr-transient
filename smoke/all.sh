#!/bin/bash
export SMOKE=$PWD/smoke
one(){ KIND=$2 timeout 60 python3 smoke/run.py "$1" > /tmp/o_$(basename $1) 2>&1; r=/tmp/o_$(basename $1); echo "RES|$1|$(grep -a '^RESULT|' $r | tail -1)"; grep -aE '^(SET|SIM)' $r | sed "s|^|RES\|$1\||"; grep -aq '^RESULT|' $r || tail -5 $r | sed "s|^|RES\|$1\|LOG |"; }
export -f one
ls smoke/new/*.py | xargs -P 4 -I{} bash -c 'one {} legacy' ; ls smoke/ref/*.py | xargs -P 4 -I{} bash -c 'one {} current'
