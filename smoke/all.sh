#!/bin/bash
D=examples/transients/data/pulse-simulation-2019
mkdir -p smoke/data; cp -r $D smoke/data/
one(){ r=/tmp/r_$(basename $1); timeout 150 python3 smoke/run.py $1 > $r 2>&1; echo "== $1 exit $?"; grep -a '^T|' $r; grep -aE "Error|error|Traceback|PULSAR" $r | sort | uniq -c | head -8 | sed 's/^/L|/'; grep -aq '^T|' $r || tail -8 $r | sed 's/^/L|/'; }
export -f one
one smoke/bench/noise_collection.py
cp /tmp/noise-dedispersed-dm20.bin $D/; cp /tmp/noise-dedispersed-dm20.bin smoke/data/pulse-simulation-2019/; cp /tmp/noise-dedispersed-dm20.bin smoke/png/
export SECONDS_=15
ls smoke/bench/*.py smoke/gr_testbenches/*.py | grep -v "epy_block\|noise_collection\|dedisperse_\|detect_[ps]\|pulse_ratio" | xargs -P 2 -I{} bash -c 'one {}'
