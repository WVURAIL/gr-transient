#!/bin/bash
export MODS=$PWD/smoke/mods
one(){ r=/tmp/o_$(echo $1 | tr / _); timeout 100 python3 smoke/run.py "$1" > $r 2>&1; n=$(echo $1 | sed 's#smoke/out_##; s/\.py//'); echo "RES|$n|$(grep -a '^RESULT|' $r | tail -1 | cut -c1-330)"; grep -a '^LEN' $r | sed "s|^|RES\|$n\||"; grep -aq '^LEN' $r || tail -5 $r | sed "s|^|RES\|$n\|LOG |"; }
export -f one
ls smoke/out_old/*.py smoke/out_new/*.py | xargs -P 4 -I{} bash -c 'one {}'
