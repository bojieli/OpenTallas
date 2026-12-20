"""Shared LEF text fixtures for tools/die_plan tests, multi-MACRO included.

WHY THIS EXISTS.  Every LEF fixture feeding this directory's cut/OBS predicates held exactly one MACRO, while a
real staged macros/*.lef routinely holds several.  The 12-16 fleet mutation sweep (COORD-RULE-MUTATE-GUARDS-1216)
found guards that a two-MACRO view defeats while their suite stays green: the reader counts another macro's metal
and reports the view as covered.  The gap was never in the predicates, it was in the fixtures -- there was no
two-MACRO LEF anywhere to test them against, so several of them have never seen one.

This is deliberately NOT scoped to one caller.  `abstract_exact`, `clock_pin_access` and `core_cut_keepout` all
read OBS and pin blocks out of the same text shape, so they share the fixture rather than each growing its own
single-macro helper, which is how the blind spot arose.

Nothing here asserts anything.  It builds text.  What the predicates should DO with a multi-MACRO view is a
behavioural question for each module's owner; see test_existing_cut_obs_scope.py, which pins today's answer for
one of them without endorsing it.

Coordinates are micrometres, matching the RECT convention of the fixtures already in this directory.
"""

DEF_SIZE = (100.0, 50.0)


def rect(x0, y0, x1, y1, indent=8):
    return "%sRECT  %g %g %g %g ;\n" % (" " * indent, x0, y0, x1, y1)


def pin(name, layer, box, use="SIGNAL", direction="INPUT"):
    """One PIN block with a single PORT rect. `box` is (x0, y0, x1, y1) in um."""
    return ("    PIN %s\n      DIRECTION %s ;\n      USE %s ;\n      PORT\n        LAYER %s ;\n%s      END\n    END %s\n"
            % (name, direction, use, layer, rect(*box, indent=10), name))


def obs(*layer_rects):
    """An OBS section. Each argument is (layer, [boxes...]), e.g. ("V4", [(1, 1, 1.2, 1.2)])."""
    if not layer_rects:
        return ""
    body = "".join("      LAYER %s ;\n%s" % (layer, "".join(rect(*b, indent=8) for b in boxes))
                   for layer, boxes in layer_rects)
    return "    OBS\n%s    END\n" % body


def macro(name, pins=(), obs_section="", size=DEF_SIZE, cls="BLOCK"):
    return ("MACRO %s\n  CLASS %s ;\n  SIZE %g BY %g ;\n%s%sEND %s\n"
            % (name, cls, size[0], size[1], "".join(pins), obs_section, name))


def lef(*macros, version="5.8", units=True):
    head = "VERSION %s ;\n" % version
    if units:
        head += "UNITS\n  DATABASE MICRONS 1000 ;\nEND UNITS\n"
    return head + "".join(macros)


# ---------------------------------------------------------------------------
# The shape the sweep used: a core that does NOT declare a cut at its pin, and a
# sibling macro in the same file that does.  A whole-file reader credits the core
# with the sibling's metal; a macro-scoped reader does not.
# ---------------------------------------------------------------------------

PIN_BOX = (1.0, 1.0, 1.2, 1.2)
CUT_BOX = (1.0, 1.0, 1.2, 1.2)


def core_without_cut(name="core", layer="M2"):
    return macro(name, pins=[pin("a", layer, PIN_BOX)], obs_section=obs(("M1", [(0.1, 0.1, 0.2, 0.2)])))


def sibling_with_cut(name="other", cut="V4"):
    return macro(name, pins=[pin("a", "M2", PIN_BOX)], obs_section=obs((cut, [CUT_BOX])))


def one_macro_no_cut():
    """A single-macro view whose core declares no cut OBS -- the shape every existing fixture uses."""
    return lef(core_without_cut())


def two_macros_only_sibling_has_the_cut(cut="V4"):
    """The same core, plus a sibling that declares the cut. The core is still bare."""
    return lef(core_without_cut(), sibling_with_cut(cut=cut))
