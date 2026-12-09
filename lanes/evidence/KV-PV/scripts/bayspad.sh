# bayspad.sh KIT... (on the build host; kit not yet past PDN): shared die_bays hooks + shared m9_tappads at global route
R=$(readlink -f /srv/opentallas-scratch2/claude/rt/current)/tools/die_plan
for K in "$@"; do t=${K##*/}
  [ -f $K/config.mk ] || { echo "$t MISSING"; continue; }
  cp -p $K/config.mk $K/config.mk.prebays_rt
  if ! grep -q bays_chain $K/config.mk; then python3 -I $R/die_bays.py patch $K >/dev/null; touch -r $K/config.mk.prebays_rt $K/config.mk; fi
  for f in die_bays.tcl die_bays_off.tcl; do cp -f $R/$f $K/$f; chmod u+w $K/$f; done
  { cat $R/m9_tappads.tcl; echo s81b_tap_obs; } > $K/diepad_obs.tcl.new && mv -f $K/diepad_obs.tcl.new $K/diepad_obs.tcl
  h=$(grep -E "export PRE_GLOBAL_ROUTE_TCL" $K/config.mk | tail -1 | sed -E 's#.*= */work/##' | tr -d ' ')
  grep -q diepad_obs $K/$h || { m=$(stat -c %y $K/$h); { echo "source /work/diepad_obs.tcl"; cat $K/$h; } > $K/$h.new && mv -f $K/$h.new $K/$h; touch -d "$m" $K/$h; }
  echo "$t bays=$(grep -c bays_chain $K/config.mk) pads=$(grep -c diepad_obs $K/$h) pdn_done=$(ls $K/run/results/asap7/*/base/2_4_floorplan_pdn.odb 2>/dev/null | wc -l)"
done
