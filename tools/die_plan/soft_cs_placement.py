"""Exact placement for declared, actually driven native CS stage banks."""
import fnmatch
import hashlib
from soft_reg_banks import validated_banks
from core_station_inventory import native_banks


def prepare(t, txt, source_sha=None, native_manifest=None, wrapper_sources=None):
    rows = validated_banks(t)
    if not rows and native_manifest is None:
        return [], set()
    from native_source_banks import prepare as prepare_sources
    sources, rows = prepare_sources(rows, txt, native_manifest, wrapper_sources or {}, source_sha)
    actual = native_banks(txt)
    sha = source_sha or hashlib.sha256(txt.encode()).hexdigest()
    used = set()
    out = list(sources)
    for row in rows:
        matches = [b for b in actual if any(fnmatch.fnmatchcase(r['name'], row['cell_glob']) for r in b['registers'])]
        if len(matches) != 1:
            raise ValueError('soft CS bank glob must select exactly one actual class/stage: '+row['id'])
        bank = matches[0]
        if not all(fnmatch.fnmatchcase(r['name'], row['cell_glob']) for r in bank['registers']):
            raise ValueError('soft CS bank glob omits actual registers: '+row['id'])
        if bank['id'] in used:
            raise ValueError('soft CS bank actual stage selected twice: '+bank['id'])
        used.add(bank['id'])
        src = str(row.get('source', ''))
        if not src.startswith('nativeRTL:') or src.rpartition('#')[2] != bank['id']:
            raise ValueError('soft CS bank stale source: '+row['id'])
        if len(row['bit_sites_um']) != bank['flops']:
            raise ValueError('soft CS bank allocation count differs from actual flops: '+row['id'])
        if src != 'nativeRTL:'+sha+'#'+bank['id']:
            # SOFTCS-STAMP-1122 (OPUS-FIX-S81-LEAF-R10): the bound body changed elsewhere (a rebind / reset relay rename moved
            # its sha) but this bank is the same actual class/stage: its glob selects exactly this one bank, every register
            # of it, and the site count equals its flops.  The sites stay valid; re-stamp to the body actually placed.
            row = dict(row, source='nativeRTL:'+sha+'#'+bank['id'], source_restamped_from=src)
        out.append(row)
    return out, {r['cell_glob'] for r in out}


def emit(rows):
    if not rows:
        return []
    specs=[]
    for row in rows:
        if any(c in row['cell_glob']+row['id'] for c in '{}\\\n'):
            raise ValueError('unsafe soft CS bank identifier')
        # SITEGRID-1123: %.9g, not %g -- 6 significant digits moved the on-grid S81 leaf t31 site 1000.296 to 1000.3, off
        # the 0.054 site grid (is_soft_cs_banks 'off row/site'); values of <= 6 digits print the same bytes as before
        sites=' '.join('{%.9g %.9g}'%tuple(p) for p in row['bit_sites_um'])
        scalars = row.get('native_scalars', [])
        if any(any(c in scalar for c in '{}\n') for scalar in scalars):
            raise ValueError('unsafe native scalar identifier')
        selectors = ' '.join('{'+scalar.replace('\\', '')+'}' for scalar in scalars)
        if scalars:
            specs.append('{{%s} {%s} {%s} %g %g {%s}}'%(row['id'],row['cell_glob'],sites,*row['bit_site_cell_um'],selectors))
        else:
            specs.append('{{%s} {%s} {%s} %g %g}'%(row['id'],row['cell_glob'],sites,*row['bit_site_cell_um']))
    body = TCL if any(r.get('native_scalars') for r in rows) else LEGACY_TCL
    return [body + ALIAS_TCL, 'is_soft_cs_banks {'+' '.join(specs)+'}']


# SOFTCS-ALIAS-1225: written by bank_alias.py between synthesis and floorplan; bound to the netlist it was read from.
ALIAS_TCL = r'''if {[file exists /work/istations_alias.tcl]} {
  source /work/istations_alias.tcl
  set is_alias_got [lindex [exec sha256sum /work/1_synth_odb.v] 0]
  if {$is_alias_got ne $is_soft_alias_netlist} {error "istations_alias.tcl belongs to netlist $is_soft_alias_netlist, this kit has $is_alias_got: run bank_alias.py again"}
}
'''


TCL=r'''
# SOFTCS-LEGAL-1201: a planned bank site that is not legal (off row, outside the core, on a reserved footprint, a hard
# core or another bank flop) is not a stop: after every legal planned site is taken, such a flop goes to the nearest
# legal site (row by row, jumping over blockers).  The first FormG2 S81 leaf placements stopped on 10 of 80 types.
proc is_cs_boxes {cy h hard boxes} {
  global ff_explicit_occ ff_y0 ff_rh
  set out {}
  foreach box $hard {lassign $box a b c d; if {$cy<$d && $b<$cy+$h} {lappend out $box}}
  for {set row [expr {int(floor(double($cy-$ff_y0)/$ff_rh))}]} {$ff_y0+$row*$ff_rh<$cy+$h} {incr row} {
    foreach var [list $ff_explicit_occ $boxes] {
      if {[dict exists $var $row]} {foreach box [dict get $var $row] {lassign $box a b c d; if {$cy<$d && $b<$cy+$h} {lappend out $box}}}
    }
  }
  return $out
}
proc is_cs_bad {cx cy w h hard boxes} {
  global ff_orient ff_sw ff_x0 ff_y0 ff_x1 ff_y1
  if {![dict exists $ff_orient $cy] || ($cx-$ff_x0)%$ff_sw!=0} {return "off row/site"}
  if {$cx<$ff_x0 || $cy<$ff_y0 || $cx+$w>$ff_x1 || $cy+$h>$ff_y1} {return "outside core"}
  if {[ff_hits_explicit $cx $cy $w $h]} {return "overlaps reserved footprint"}
  foreach box [is_cs_boxes $cy $h $hard $boxes] {
    lassign $box a b c d
    if {$cx<$c && $a<$cx+$w} {return "overlaps another allocation"}
  }
  return ""
}
proc is_cs_take {var cx cy w h} {
  upvar 1 $var boxes
  global ff_y0 ff_rh
  for {set row [expr {int(floor(double($cy-$ff_y0)/$ff_rh))}]} {$ff_y0+$row*$ff_rh<$cy+$h} {incr row} {
    dict lappend boxes $row [list $cx $cy [expr {$cx+$w}] [expr {$cy+$h}]]
  }
}
# -> {x y distance} of the nearest legal site within `limit` dbu (L1), or {}
proc is_cs_near {cx cy w h hard boxes limit} {
  global ff_orient ff_sw ff_x0 ff_y0 ff_x1 ff_rh
  set base [expr {$ff_y0+int(floor(double($cy-$ff_y0)/$ff_rh+0.5))*$ff_rh}]
  set start [expr {$ff_x0+int(floor(double($cx-$ff_x0)/$ff_sw+0.5))*$ff_sw}]
  set best {}; set bd [expr {$limit+1}]
  for {set k 0} {($k-1)*$ff_rh<$bd} {incr k} {
    foreach y [expr {$k==0 ? [list $base] : [list [expr {$base+$k*$ff_rh}] [expr {$base-$k*$ff_rh}]]}] {
      set dy [expr {abs($y-$cy)}]
      if {$dy>=$bd || ![dict exists $ff_orient $y]} continue
      set row [is_cs_boxes $y $h $hard $boxes]
      foreach dir {1 -1} {
        set x $start
        if {$x<$ff_x0} {set x $ff_x0}
        if {$x+$w>$ff_x1} {set x [expr {$ff_x0+(($ff_x1-$w-$ff_x0)/$ff_sw)*$ff_sw}]}
        while {$x>=$ff_x0 && $x+$w<=$ff_x1 && abs($x-$cx)+$dy<$bd} {
          set hit {}
          foreach box $row {lassign $box a b c d; if {$x<$c && $a<$x+$w} {set hit $box; break}}
          if {$hit eq ""} {
            if {[ff_hits_explicit $x $y $w $h]} {incr x [expr {$dir*$ff_sw}]; continue}
            set bd [expr {abs($x-$cx)+$dy}]; set best [list $x $y $bd]
            break
          }
          lassign $hit a b c d
          if {$dir>0} {set x [expr {$ff_x0+(($c-$ff_x0+$ff_sw-1)/$ff_sw)*$ff_sw}]} else {
            if {$a-$w<$ff_x0} break
            set x [expr {$ff_x0+(($a-$w-$ff_x0)/$ff_sw)*$ff_sw}]
          }
        }
      }
    }
  }
  return $best
}
# SOFTCS-EDGE-1122 (OPUS-FIX-S81-LEAF-R10): a bank flop whose mapped master is wider than the allocation cell (the bank's async-reset
# valid flop, DFFASRHQNx1, in a bank sized for DFFHQNx1) takes a site with no other bank site of the same row under its width; the
# actual-width overlap checks below still guard every placement.  -> {sites edges}
proc is_cs_edge_reorder {names sites insts adjuncts fw dbu} {
  set wide {}
  foreach nm $names {
    set i [dict get $insts $nm]; set w [[$i getMaster] getWidth]
    if {[dict exists $adjuncts $nm]} {foreach a [dict get $adjuncts $nm] {incr w [[$a getMaster] getWidth]}}
    if {$w>$fw*$dbu+1} {lappend wide [list $nm $w]}
  }
  if {![llength $wide]} {return [list $sites {}]}
  set k 0; set idx {}; foreach nm $names {dict set idx $nm $k; incr k}
  set used {}; set edges {}
  foreach pair $wide {
    lassign $pair nm w; set wum [expr {double($w)/$dbu}]; set best -1
    for {set j 0} {$j<[llength $sites]} {incr j} {
      if {[dict exists $used $j]} continue
      lassign [lindex $sites $j] x y; set clear 1
      foreach s $sites {lassign $s sx sy; if {abs($sy-$y)<1e-6 && $sx>$x+1e-6 && $sx<$x+$wum-1e-6} {set clear 0; break}}
      if {$clear} {set best $j; break}
    }
    if {$best<0} {error "soft CS bank mapped master exceeds footprint and no edge site is free: $nm"}
    set k [dict get $idx $nm]
    set a [lindex $sites $k]; set b [lindex $sites $best]; lset sites $k $b; lset sites $best $a
    dict set used $k 1; dict set edges $nm 1
  }
  return [list $sites $edges]
}
# Preflight every declared CS bank before moving any of its mapped flops.
proc is_soft_cs_banks {banks} {
  global ff_blk ff_dbu ff_orient ff_sw ff_x0 ff_y0 ff_x1 ff_y1 ff_explicit_occ ff_rh is_n is_fh
  set moves {}; set owned {}; set boxes {}; set hard {}; set deferred {}
  foreach inst [$ff_blk getInsts] {
    if {[[$inst getMaster] isBlock]} {
      set bb [$inst getBBox]
      lappend hard [list [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]]
    }
  }
  set bynet {}
  set need_native 0
  foreach bank $banks {if {[llength [lindex $bank 5]]} {set need_native 1}}
  if {$need_native} {
    foreach net [$ff_blk getNets] {
      set nn [string map {\\ {} . /} [$net getName]]
      set parts [split $nn /]
      for {set j 0} {$j<[llength $parts]} {incr j} {
        dict lappend bynet [join [lrange $parts $j end] /] $net
      }
    }
  }
  foreach bank $banks {
    lassign $bank id pat sites fw fh scalars
    set names {}; set insts {}; set adjuncts {}
    if {[llength $scalars]} {
      # Resolve exact scalar Q-net identity, including hierarchy prefix, before
      # placement. A count or cell-name order cannot identify split array bits.
      foreach scalar $scalars {
        set key [string map {\\ {} . /} $scalar]
        set candidates {}
        if {[dict exists $bynet $key]} {set candidates [lsort -unique [dict get $bynet $key]]}
        if {[llength $candidates]!=1} {error "native source $id scalar net missing/ambiguous: $scalar"}
        set net [lindex $candidates 0]; set chain {}; set visited {}
        while {1} {
          set netname [$net getName]
          if {[dict exists $visited $netname]} {error "native source scalar driver cycle: $scalar"}
          dict set visited $netname 1
          set drivers {}
          foreach term [$net getITerms] {
            if {[$term getIoType] eq "OUTPUT"} {lappend drivers $term}
          }
          if {[llength $drivers]!=1} {error "native source $id scalar lacks one Q driver: $scalar"}
          set term [lindex $drivers 0]; set i [$term getInst]
          set mastername [[$i getMaster] getName]
          if {[string match *DFF* $mastername]} break
          if {(![string match INV* $mastername] && ![string match BUF* $mastername]) || [llength $chain]>=4} {
            error "native source $id scalar is not mapped DFF Q/unary alias: $scalar"
          }
          set inputs {}; set outputs 0
          foreach pin [$i getITerms] {
            if {[$pin getSigType] in {POWER GROUND}} continue
            if {[$pin getIoType] eq "INPUT"} {lappend inputs $pin}
            if {[$pin getIoType] eq "OUTPUT"} {incr outputs}
          }
          if {[llength $inputs]!=1 || $outputs!=1} {error "native source scalar non-unary alias: $scalar"}
          lappend chain $i
          set net [[lindex $inputs 0] getNet]
          if {$net eq "NULL" || $net eq ""} {error "native source scalar floating alias: $scalar"}
        }
        foreach member [concat [list $i] $chain] {
          set nm [string map {\\ {}} [$member getName]]
          if {[dict exists $owned $nm]} {error "native source scalar Q driver reused/merged: $scalar $nm"}
          dict set owned $nm 1
        }
        dict set adjuncts $scalar [lreverse $chain]
        dict set insts $scalar $i; lappend names $scalar
      }
    } else {
      foreach i [$ff_blk getInsts] {
        set nm [string map {\\ {}} [$i getName]]
        if {![string match $pat $nm] || ![string match *DFF* [[$i getMaster] getName]]} continue
        if {[dict exists $owned $nm]} {error "soft CS bank duplicate mapped flop: $nm"}
        dict set owned $nm 1
        dict set insts $nm $i; lappend names $nm
      }
      set names [lsort -dictionary $names]
    }
    # SOFTCS-ALIAS-1225: the flop of a one-bit slice (a bank's valid bits) that synthesis named after another alias of its output wire;
    # bank_alias.py lists them in /work/istations_alias.tcl (is_soft_alias), with the bits the RTL never reads (is_soft_unused)
    if {[info exists ::is_soft_alias] && [dict exists $::is_soft_alias $id]} {
      foreach want [dict get $::is_soft_alias $id] {
        set hit {}
        foreach i [$ff_blk getInsts] {if {[string map {\\ {}} [$i getName]] eq $want && [string match *DFF* [[$i getMaster] getName]]} {lappend hit $i}}
        if {[llength $hit]!=1} {error "soft CS bank $id alias flop not in the netlist: $want"}
        if {[dict exists $owned $want]} {error "soft CS bank duplicate mapped flop: $want"}
        dict set owned $want 1
        dict set insts $want [lindex $hit 0]; lappend names $want
      }
    }
    if {[info exists ::env(OT_SOFT_CS_COMPLETE)] && $::env(OT_SOFT_CS_COMPLETE) eq "1"} {
      set unused {}
      if {[info exists ::is_soft_unused] && [dict exists $::is_soft_unused $id]} {set unused [dict get $::is_soft_unused $id]}
      if {[llength $names]+[llength $unused] != [llength $sites]} {error "soft CS bank $id: [llength $names] flops and [llength $unused] unused bits ($unused) for [llength $sites] sites; bank_alias.py names the missing bits"}
    }
    # SOFTCS-MERGE-1130: synthesis may merge equal native replica flops, so a bank can map to fewer flops than sites (the
    # spare sites stay free); more flops than sites, or none, is still refused
    set alloc [llength $sites]
    if {![llength $names] || [llength $names] > $alloc} {error "soft CS bank $id actual mapped count [llength $names] != allocation $alloc"}
    if {[llength $names] < $alloc} {puts "OT_SOFT_CS_MERGED $id mapped [llength $names] of $alloc sites"}
    lassign [is_cs_edge_reorder $names $sites $insts $adjuncts $fw $ff_dbu] sites edges
    set sites [lrange $sites 0 [expr {[llength $names]-1}]]
    foreach nm $names site $sites {
      set i [dict get $insts $nm]; set m [$i getMaster]
      lassign $site x y
      set cx [expr {round($x*$ff_dbu)}]; set cy [expr {round($y*$ff_dbu)}]
      set members [list $i]
      if {[dict exists $adjuncts $nm]} {set members [concat $members [dict get $adjuncts $nm]]}
      set w 0; set h 0
      foreach member $members {
        set mm [$member getMaster]
        incr w [$mm getWidth]
        set h [expr {max($h,[$mm getHeight])}]
      }
      if {($w>$fw*$ff_dbu+1 && ![dict exists $edges $nm]) || $h>$fh*$ff_dbu+1} {error "soft CS bank $id mapped master exceeds footprint: $nm"}
      if {[is_cs_bad $cx $cy $w $h $hard $boxes] ne ""} {lappend deferred [list $id $nm $members $cx $cy $w $h]; continue}
      is_cs_take boxes $cx $cy $w $h
      set mx $cx
      foreach member $members {
        set mm [$member getMaster]
        set mw [$mm getWidth]; set mh [$mm getHeight]
        lappend moves [list $member [$member getName] $mx $cy $mw $mh $id]
        incr mx $mw
      }
    }
  }
  set far 0; set shifted 0
  foreach item $deferred {
    lassign $item id nm members px py w h
    set spot [is_cs_near $px $py $w $h $hard $boxes [expr {200*$ff_dbu}]]
    if {$spot eq ""} {error "soft CS bank $id no legal site within 200 um of $px $py: $nm"}
    lassign $spot cx cy dist
    if {$dist>$far} {set far $dist}
    incr shifted
    is_cs_take boxes $cx $cy $w $h
    set mx $cx
    foreach member $members {
      set mm [$member getMaster]
      lappend moves [list $member [$member getName] $mx $cy [$mm getWidth] [$mm getHeight] $id]
      incr mx [$mm getWidth]
    }
  }
  if {$shifted} {puts "OT_SOFT_CS_MOVED $shifted flops to the nearest legal site, max [expr {$far/double($ff_dbu)}] um"}
  foreach move $moves {
    lassign $move i nm cx cy w h id
    $i setPlacementStatus PLACED; $i setOrient [dict get $ff_orient $cy]
    $i setLocation $cx $cy; $i setPlacementStatus FIRM
    for {set row [expr {int(floor(double($cy-$ff_y0)/$ff_rh))}]} {$ff_y0+$row*$ff_rh<$cy+$h} {incr row} {
      dict lappend ff_explicit_occ $row [list $cx $cy [expr {$cx+$w}] [expr {$cy+$h}]]
    }
    puts $is_fh "$nm\tsoftcs:$id\t[expr {$cx/double($ff_dbu)}]\t[expr {$cy/double($ff_dbu)}]\t-"
    incr is_n
  }
  puts "OT_SOFT_CS_BANKS: [llength $banks] banks [llength $moves] mapped cells FIRM"
}
'''


def preserve_drivers(txt, rows):
    """Keep only the selected, actually driven registers through synthesis.

    The post-synthesis Tcl count guard remains mandatory; keep is no substitute
    for checking that each declared scalar FF was physically realized.
    """
    import re
    from core_station_inventory import REG
    globs=[r['cell_glob'] for r in rows if not r.get('native_scalars')]
    def add(match):
        if any(fnmatch.fnmatchcase(match.group(3),g) for g in globs):
            return '(* keep = 1 *) '+match.group(0)
        return match.group(0)
    return REG.sub(add,txt)

# Preserve legacy generated kits byte for byte unless native source banks opt in.
LEGACY_TCL = r'''
# SOFTCS-LEGAL-1201: a planned bank site that is not legal (off row, outside the core, on a reserved footprint, a hard
# core or another bank flop) is not a stop: after every legal planned site is taken, such a flop goes to the nearest
# legal site (row by row, jumping over blockers).  The first FormG2 S81 leaf placements stopped on 10 of 80 types.
proc is_cs_boxes {cy h hard boxes} {
  global ff_explicit_occ ff_y0 ff_rh
  set out {}
  foreach box $hard {lassign $box a b c d; if {$cy<$d && $b<$cy+$h} {lappend out $box}}
  for {set row [expr {int(floor(double($cy-$ff_y0)/$ff_rh))}]} {$ff_y0+$row*$ff_rh<$cy+$h} {incr row} {
    foreach var [list $ff_explicit_occ $boxes] {
      if {[dict exists $var $row]} {foreach box [dict get $var $row] {lassign $box a b c d; if {$cy<$d && $b<$cy+$h} {lappend out $box}}}
    }
  }
  return $out
}
proc is_cs_bad {cx cy w h hard boxes} {
  global ff_orient ff_sw ff_x0 ff_y0 ff_x1 ff_y1
  if {![dict exists $ff_orient $cy] || ($cx-$ff_x0)%$ff_sw!=0} {return "off row/site"}
  if {$cx<$ff_x0 || $cy<$ff_y0 || $cx+$w>$ff_x1 || $cy+$h>$ff_y1} {return "outside core"}
  if {[ff_hits_explicit $cx $cy $w $h]} {return "overlaps reserved footprint"}
  foreach box [is_cs_boxes $cy $h $hard $boxes] {
    lassign $box a b c d
    if {$cx<$c && $a<$cx+$w} {return "overlaps another allocation"}
  }
  return ""
}
proc is_cs_take {var cx cy w h} {
  upvar 1 $var boxes
  global ff_y0 ff_rh
  for {set row [expr {int(floor(double($cy-$ff_y0)/$ff_rh))}]} {$ff_y0+$row*$ff_rh<$cy+$h} {incr row} {
    dict lappend boxes $row [list $cx $cy [expr {$cx+$w}] [expr {$cy+$h}]]
  }
}
# -> {x y distance} of the nearest legal site within `limit` dbu (L1), or {}
proc is_cs_near {cx cy w h hard boxes limit} {
  global ff_orient ff_sw ff_x0 ff_y0 ff_x1 ff_rh
  set base [expr {$ff_y0+int(floor(double($cy-$ff_y0)/$ff_rh+0.5))*$ff_rh}]
  set start [expr {$ff_x0+int(floor(double($cx-$ff_x0)/$ff_sw+0.5))*$ff_sw}]
  set best {}; set bd [expr {$limit+1}]
  for {set k 0} {($k-1)*$ff_rh<$bd} {incr k} {
    foreach y [expr {$k==0 ? [list $base] : [list [expr {$base+$k*$ff_rh}] [expr {$base-$k*$ff_rh}]]}] {
      set dy [expr {abs($y-$cy)}]
      if {$dy>=$bd || ![dict exists $ff_orient $y]} continue
      set row [is_cs_boxes $y $h $hard $boxes]
      foreach dir {1 -1} {
        set x $start
        if {$x<$ff_x0} {set x $ff_x0}
        if {$x+$w>$ff_x1} {set x [expr {$ff_x0+(($ff_x1-$w-$ff_x0)/$ff_sw)*$ff_sw}]}
        while {$x>=$ff_x0 && $x+$w<=$ff_x1 && abs($x-$cx)+$dy<$bd} {
          set hit {}
          foreach box $row {lassign $box a b c d; if {$x<$c && $a<$x+$w} {set hit $box; break}}
          if {$hit eq ""} {
            if {[ff_hits_explicit $x $y $w $h]} {incr x [expr {$dir*$ff_sw}]; continue}
            set bd [expr {abs($x-$cx)+$dy}]; set best [list $x $y $bd]
            break
          }
          lassign $hit a b c d
          if {$dir>0} {set x [expr {$ff_x0+(($c-$ff_x0+$ff_sw-1)/$ff_sw)*$ff_sw}]} else {
            if {$a-$w<$ff_x0} break
            set x [expr {$ff_x0+(($a-$w-$ff_x0)/$ff_sw)*$ff_sw}]
          }
        }
      }
    }
  }
  return $best
}
# SOFTCS-EDGE-1122 (OPUS-FIX-S81-LEAF-R10): a bank flop whose mapped master is wider than the allocation cell (the bank's async-reset
# valid flop, DFFASRHQNx1, in a bank sized for DFFHQNx1) takes a site with no other bank site of the same row under its width; the
# actual-width overlap checks below still guard every placement.  -> {sites edges}
proc is_cs_edge_reorder {names sites insts adjuncts fw dbu} {
  set wide {}
  foreach nm $names {
    set i [dict get $insts $nm]; set w [[$i getMaster] getWidth]
    if {[dict exists $adjuncts $nm]} {foreach a [dict get $adjuncts $nm] {incr w [[$a getMaster] getWidth]}}
    if {$w>$fw*$dbu+1} {lappend wide [list $nm $w]}
  }
  if {![llength $wide]} {return [list $sites {}]}
  set k 0; set idx {}; foreach nm $names {dict set idx $nm $k; incr k}
  set used {}; set edges {}
  foreach pair $wide {
    lassign $pair nm w; set wum [expr {double($w)/$dbu}]; set best -1
    for {set j 0} {$j<[llength $sites]} {incr j} {
      if {[dict exists $used $j]} continue
      lassign [lindex $sites $j] x y; set clear 1
      foreach s $sites {lassign $s sx sy; if {abs($sy-$y)<1e-6 && $sx>$x+1e-6 && $sx<$x+$wum-1e-6} {set clear 0; break}}
      if {$clear} {set best $j; break}
    }
    if {$best<0} {error "soft CS bank mapped master exceeds footprint and no edge site is free: $nm"}
    set k [dict get $idx $nm]
    set a [lindex $sites $k]; set b [lindex $sites $best]; lset sites $k $b; lset sites $best $a
    dict set used $k 1; dict set edges $nm 1
  }
  return [list $sites $edges]
}
# Preflight every declared CS bank before moving any of its mapped flops.
proc is_soft_cs_banks {banks} {
  global ff_blk ff_dbu ff_orient ff_sw ff_x0 ff_y0 ff_x1 ff_y1 ff_explicit_occ ff_rh is_n is_fh
  set moves {}; set owned {}; set boxes {}; set hard {}; set deferred {}
  foreach inst [$ff_blk getInsts] {
    if {[[$inst getMaster] isBlock]} {
      set bb [$inst getBBox]
      lappend hard [list [$bb xMin] [$bb yMin] [$bb xMax] [$bb yMax]]
    }
  }
  foreach bank $banks {
    lassign $bank id pat sites fw fh
    set names {}; set insts {}
    foreach i [$ff_blk getInsts] {
      set nm [string map {\\ {}} [$i getName]]
      if {![string match $pat $nm] || ![string match *DFF* [[$i getMaster] getName]]} continue
      if {[dict exists $owned $nm]} {error "soft CS bank duplicate mapped flop: $nm"}
      dict set owned $nm 1
      dict set insts $nm $i; lappend names $nm
    }
    set names [lsort -dictionary $names]
    # SOFTCS-ALIAS-1225: the flop of a one-bit slice (a bank's valid bits) that synthesis named after another alias of its output wire;
    # bank_alias.py lists them in /work/istations_alias.tcl (is_soft_alias), with the bits the RTL never reads (is_soft_unused)
    if {[info exists ::is_soft_alias] && [dict exists $::is_soft_alias $id]} {
      foreach want [dict get $::is_soft_alias $id] {
        set hit {}
        foreach i [$ff_blk getInsts] {if {[string map {\\ {}} [$i getName]] eq $want && [string match *DFF* [[$i getMaster] getName]]} {lappend hit $i}}
        if {[llength $hit]!=1} {error "soft CS bank $id alias flop not in the netlist: $want"}
        if {[dict exists $owned $want]} {error "soft CS bank duplicate mapped flop: $want"}
        dict set owned $want 1
        dict set insts $want [lindex $hit 0]; lappend names $want
      }
    }
    if {[info exists ::env(OT_SOFT_CS_COMPLETE)] && $::env(OT_SOFT_CS_COMPLETE) eq "1"} {
      set unused {}
      if {[info exists ::is_soft_unused] && [dict exists $::is_soft_unused $id]} {set unused [dict get $::is_soft_unused $id]}
      if {[llength $names]+[llength $unused] != [llength $sites]} {error "soft CS bank $id: [llength $names] flops and [llength $unused] unused bits ($unused) for [llength $sites] sites; bank_alias.py names the missing bits"}
    }
    # SOFTCS-MERGE-1130: synthesis may merge equal native replica flops, so a bank can map to fewer flops than sites (the
    # spare sites stay free); more flops than sites, or none, is still refused
    set alloc [llength $sites]
    if {![llength $names] || [llength $names] > $alloc} {error "soft CS bank $id actual mapped count [llength $names] != allocation $alloc"}
    if {[llength $names] < $alloc} {puts "OT_SOFT_CS_MERGED $id mapped [llength $names] of $alloc sites"}
    lassign [is_cs_edge_reorder $names $sites $insts {} $fw $ff_dbu] sites edges
    set sites [lrange $sites 0 [expr {[llength $names]-1}]]
    foreach nm $names site $sites {
      set i [dict get $insts $nm]; set m [$i getMaster]
      lassign $site x y
      set cx [expr {round($x*$ff_dbu)}]; set cy [expr {round($y*$ff_dbu)}]
      set w [$m getWidth]; set h [$m getHeight]
      if {($w>$fw*$ff_dbu+1 && ![dict exists $edges $nm]) || $h>$fh*$ff_dbu+1} {error "soft CS bank $id mapped master exceeds footprint: $nm"}
      if {[is_cs_bad $cx $cy $w $h $hard $boxes] ne ""} {lappend deferred [list $id $nm [list $i] $cx $cy $w $h]; continue}
      is_cs_take boxes $cx $cy $w $h
      lappend moves [list $i $nm $cx $cy $w $h $id]
    }
  }
  set far 0; set shifted 0
  foreach item $deferred {
    lassign $item id nm members px py w h
    set spot [is_cs_near $px $py $w $h $hard $boxes [expr {200*$ff_dbu}]]
    if {$spot eq ""} {error "soft CS bank $id no legal site within 200 um of $px $py: $nm"}
    lassign $spot cx cy dist
    if {$dist>$far} {set far $dist}
    incr shifted
    is_cs_take boxes $cx $cy $w $h
    lappend moves [list [lindex $members 0] $nm $cx $cy $w $h $id]
  }
  if {$shifted} {puts "OT_SOFT_CS_MOVED $shifted flops to the nearest legal site, max [expr {$far/double($ff_dbu)}] um"}
  foreach move $moves {
    lassign $move i nm cx cy w h id
    $i setPlacementStatus PLACED; $i setOrient [dict get $ff_orient $cy]
    $i setLocation $cx $cy; $i setPlacementStatus FIRM
    for {set row [expr {int(floor(double($cy-$ff_y0)/$ff_rh))}]} {$ff_y0+$row*$ff_rh<$cy+$h} {incr row} {
      dict lappend ff_explicit_occ $row [list $cx $cy [expr {$cx+$w}] [expr {$cy+$h}]]
    }
    puts $is_fh "$nm\tsoftcs:$id\t[expr {$cx/double($ff_dbu)}]\t[expr {$cy/double($ff_dbu)}]\t-"
    incr is_n
  }
  puts "OT_SOFT_CS_BANKS: [llength $banks] banks [llength $moves] actual flops FIRM"
}
'''
