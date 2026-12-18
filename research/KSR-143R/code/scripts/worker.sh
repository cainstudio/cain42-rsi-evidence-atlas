#!/bin/sh
# KSR-143R phase 2, resumable: Experiment B (2 workers) then Experiment A (2 processes).
cd /root/cain-studio-platform || exit 1
/usr/bin/python3 -m cain.ksr143r.run B --worker 0 --workers 2 & P0=$!
/usr/bin/python3 -m cain.ksr143r.run B --worker 1 --workers 2 & P1=$!
wait $P0 || exit 1; wait $P1 || exit 1
/usr/bin/python3 -m cain.ksr143r.run A --procs 2 || exit 1
echo "ksr143r phase 2 finished"
