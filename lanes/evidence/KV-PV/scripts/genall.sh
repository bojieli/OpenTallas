#!/bin/bash
cd $HOME/tmp/kv-pv
bash genone.sh kv3_pv_v1 epyc13 &
n=0
for t in kv3_pv_v1n kv3_pv_v12 kv3_pv_v2e kv3_pv_v2n kv3_pv_v2ne kv3_pv_v3e kv3_pv_v3n kv3_pv_v3ne kv3_pv_v4 kv3_pv_v4e kv3_pv_v4n kv3_pv_v4ne kv3_pv_v5 kv3_pv_v5ne kv3_pv_v6 kv3_pv_v6e kv3_pv_v6ne; do
  while [ $(jobs -rp | wc -l) -ge 6 ]; do wait -n; done
  n=$((n+1)); h=epyc13; [ $((n%2)) = 0 ] && h=epyc9
  bash genone.sh $t $h &
  sleep 20
done
wait
echo "$(date +%T) GENALL done" >> genall.tsv
