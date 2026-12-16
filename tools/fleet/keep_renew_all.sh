MODE="$1"
for h in epyc7 epyc8 epyc9 epyc10 epyc13 epyc14 intel3 hub; do
  if [ $h = hub ]; then out=$(timeout 280 python3 /home/ubuntu/bin/keep_renew.py $MODE); else out=$(timeout 280 ssh -o BatchMode=yes $h "python3 - $MODE" < /home/ubuntu/bin/keep_renew.py 2>/dev/null); fi
  echo "$h $out"
done
