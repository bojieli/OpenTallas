"""The calendar compiler stops without a define list (layer_prog/slice_source.bind_defines).  The tests here run the unbound RTL unless they
set a list themselves, so they say so."""
import os

os.environ.setdefault('OT_S81_SELECTED_DEFINES', 'none')
os.environ.setdefault('OT_S81_SLICE_ARRIVALS', 'none')      # same rule for the slice arrivals (layer_prog/leaf_wait.py)
