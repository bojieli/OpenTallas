"""Every name kit_wave.py reads must exist: a name that lives only in a sibling closure crashed all kit launches (NameError on_hub, 12-23)."""
import builtins
import pathlib
import symtable

SRC = pathlib.Path(__file__).with_name("kit_wave.py")


def undefined_names(source):
    top = symtable.symtable(source, "kit_wave.py", "exec")
    known = {s.get_name() for s in top.get_symbols() if s.is_assigned() or s.is_imported() or s.is_namespace()}
    known |= set(dir(builtins)) | {"__file__", "__name__", "__doc__"}
    bad, todo = set(), [top]
    while todo:
        t = todo.pop()
        todo += t.get_children()
        for s in t.get_symbols():
            if s.is_global() and s.is_declared_global() and s.is_assigned():
                known.add(s.get_name())
    todo = [top]
    while todo:
        t = todo.pop()
        todo += t.get_children()
        bad |= {(s.get_name(), t.get_name()) for s in t.get_symbols() if s.is_global() and s.is_referenced() and s.get_name() not in known}
    return bad


def test_no_undefined_names():
    assert undefined_names(SRC.read_text()) == set()


def test_sibling_closure_name_is_found():
    src = "def f(G):\n    def a():\n        on_hub = G\n        return on_hub\n    def b():\n        return on_hub\n    return a, b\n"
    assert undefined_names(src) == {("on_hub", "b")}
