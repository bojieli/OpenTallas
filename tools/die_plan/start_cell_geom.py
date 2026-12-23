#!/usr/bin/env python3
"""start_cell_geom.py : the footprint of a REAL START stage row (one source of truth for every START rectangle).

Legacy model (`legacy`): a stage of n flops reserved n * 1.08 um (DFFHQNx1 only).  That cannot hold the real cells: the RTL flops
(ot_dp_landing_origin / ot_dp_rrelay) reset SYNCHRONOUSLY and ASAP7 has no sync-reset flop, so every flop is DFFHQNx1 + one NOR2xp33
(D = NOR(QN_prev, rst)), plus the legal-row overhead below.  `real` (the default) reserves, per row of n flops (all numbers LEF / platform, in
sites of 0.054 um, row height 0.27):

  flop pitch      DFFHQNx1 20 + NOR2xp33 4                    = 24 sites (1.296 um)       asap7sc7p5t_28_R_1x LEF SIZE
  stage periphery BUFx4 clock buffer 7 + 6 INVx1 3 each = 25 sites, once per stage of >= 3 flops (row 0)
                  (the cells of start_cells.py's gate-level twins; a relay is DFF + INV = 23 sites, inside the 24-site pitch)
  well taps       TAPCELL_ASAP7 2 sites each; tapcell -distance 25 = a column every 24.948 um per row, so a row of length L holds at most
                  floor(L / 24.948) + 1 of them (any phase)    platforms/asap7/openRoad/tapcell.tcl, reset_tree.RELAY_TAP_PITCH_UM
  row-end gaps    1 site at each end                           legalizer margin
Hold between neighbouring flops of one row (measured, OpenSTA, FF corner, ideal clock, no wire: flop->NOR->flop slack +32.3 ps, TT +48.0 ps,
library hold 8.27 / 7.95 ps): 0 delay cells.  A row of 32 flops: 32*24 + 7 + 2 + 4 = 799 sites = 43.146 um (legacy 34.56, +24.8 %).
"""
import math

SITE_UM, ROW_UM = 0.054, 0.27
DFF_SITES, NOR_SITES, INV_SITES, CLKBUF_SITES, TAP_SITES, END_GAP_SITES = 20, 4, 3, 7, 2, 1
BUF_SITES = CLKBUF_SITES + 6 * INV_SITES      # per-stage periphery: BUFx4 clock buffer 7 + 6 INVx1 (reset, input, output of the origin twin; reset, data, output of one falling-edge output flop twin: start_cells.py) = 25
TAP_PITCH_UM = 24.948
BUF_MIN_FLOPS = 3
MODELS = ("real", "legacy")
LEGACY_FLOP_W_UM = 1.08
_model = "real"


def set_model(name):
    global _model
    if name not in MODELS:
        raise ValueError(f"cell model {name!r}, want one of {MODELS}")
    _model = name


def model():
    return _model


def flop_pitch_um():
    """width of one flop's rectangle in flop_rects_um"""
    return LEGACY_FLOP_W_UM if _model == "legacy" else (DFF_SITES + NOR_SITES) * SITE_UM


def row_start_um():
    """offset of the first flop from the row rectangle's left edge"""
    return 0.0 if _model == "legacy" else END_GAP_SITES * SITE_UM


def row_sites(n_row, buf=False):
    """sites a row of n_row flops needs (real model; buf = it also holds the stage's clock buffer)"""
    core = (DFF_SITES + NOR_SITES) * n_row + (BUF_SITES if buf else 0) + 2 * END_GAP_SITES
    return core + TAP_SITES * (int(core * SITE_UM // TAP_PITCH_UM) + 1)


def row_width_um(n_row, stage_flops=None):
    """rectangle width of a row of n_row flops of a stage of stage_flops (None = n_row): the first row of a stage of >= BUF_MIN_FLOPS flops holds its buffer"""
    if _model == "legacy":
        return n_row * LEGACY_FLOP_W_UM
    sf = n_row if stage_flops is None else stage_flops
    return round(row_sites(n_row, buf=sf >= BUF_MIN_FLOPS) * SITE_UM, 4)


def stage_flops_from_width(w_um, row_flops=8):
    """inverse for a manifest that only carries the rectangle: the largest n whose row (single row, stage = n) fits w_um"""
    n = 1
    while row_width_um(n + 1) <= w_um + 1e-6 and n < row_flops * 64:
        n += 1
    return n
