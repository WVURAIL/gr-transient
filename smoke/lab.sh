#!/bin/bash
cd smoke/lab; for k in "logmag -dir D" "smith -dir D" "noise_figure -dir D"; do echo "LAB|$k|$($V t.py $k 2>&1 | tail -2 | tr '\n' ' ' | cut -c1-330)"; done; echo "LAB|plots|$($V plots.py 2>&1 | grep -c '^ok') ok, $($V plots.py 2>&1 | grep -c '^FAIL') fail"
