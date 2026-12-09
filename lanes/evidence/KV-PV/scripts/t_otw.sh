set -e
D=/tmp/kvpv_otwtest; mkdir -p $D; cp ~/tmp/kv-dispatch/S14c/stack14_go.sh $D/go_copy.sh
sed -n '/^python3 - "\$D\/go_copy.sh"/,/^PY$/p' ~/tmp/kv-pv/kvrun.sh > $D/patch.sh; D=$D bash $D/patch.sh
bash -n $D/go_copy.sh; grep -c "^otw\|^  otw " $D/go_copy.sh; grep -n "otw" $D/go_copy.sh | cut -c1-100
