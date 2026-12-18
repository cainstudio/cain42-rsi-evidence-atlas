#!/bin/bash
cd /root/cain-work/osengine-b1993f-20261218/ksr143r/rerun
D="docker run --rm --network none --memory 600m --user 0 -e PYTHONDONTWRITEBYTECODE=1 -v $PWD/src:/work:ro -v $PWD/priv:/root/.cain-ksr143r -w /work cain43-cleanroom:c65c37a"
date -u +%FT%TZ > START
{ time ( $D python -m cain.ksr143r.run B --worker 0 --workers 2 & $D python -m cain.ksr143r.run B --worker 1 --workers 2 & wait ) ; } > runB.log 2>&1
{ time ( $D python -m cain.ksr143r.run2b 0 2 & $D python -m cain.ksr143r.run2b 1 2 & wait ) ; } > run2b.log 2>&1
date -u +%FT%TZ > END
