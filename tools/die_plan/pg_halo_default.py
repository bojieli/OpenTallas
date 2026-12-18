"""PG-EDGE-HALO-2 (KV-PV-REBUILD 12-18): the default tile-PG halo of the kv_cland *_ns ring cores, shared by gen_phys.core_pg_halos,
kv_cland_pghalo_overlay and the raw-key readers (adv_geom_static ADV-PG-EDGE-PIN, adv_pg_halo_applied), so the class and the value
exist once.  A hard_cores[] row whose `module` (not physical_master) matches NS_MODULE and whose pg_halo_um is absent or null gets
HALO_UM; any other value, 0 included (= off), is explicit and wins.  Rationale and measurements: gen_phys.core_pg_halos."""
import re

NS_MODULE = re.compile(r"^kv_cland_w[0-9]+_ns_")
HALO_UM = 1.296


def defaulted(hc):
    """True when the hard-core row gets the default: ns module and no pg_halo_um (absent or null)"""
    return isinstance(hc, dict) and hc.get("pg_halo_um") is None and bool(NS_MODULE.match(str(hc.get("module") or "")))


def effective_halo_um(hc):
    """the halo the kit uses for a hard-core row: the default, else the row's own value (absent/0/null = 0)"""
    return HALO_UM if defaulted(hc) else float(hc.get("pg_halo_um") or 0.0)
