#!/bin/bash
# all four decisive runs
set -u
O=$1; H=$(cd "$(dirname "$0")" && pwd)
bash $H/run.sh $O run R0
bash $H/run.sh $O run C1 +SBF=2
bash $H/run.sh $O run C2 +STN=0
bash $H/run.sh $O run R0b +SEED=7 +PAT=1 +NBEAT=40
python3 $H/check.py $O $O/R0.log $O/C1.log $O/C2.log $O/R0b.log
