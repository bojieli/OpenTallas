#!/usr/bin/env python3
"""Which level of a module's port resets it?  Reads the RTL by evaluating it, not by its spelling.

Reader(get).port(module, port) -> set of
    0 / 1             the port at this level forces registers to constants, and at the other level lets them load data
    'edge'            at least one of them has an asynchronous edge on the port, and its first `if` agrees with that edge
    ('u', reason)     a use this reader cannot decide.  Whoever asks must not call such a port good
An empty set: the port is read, but no register is reset by it (data, enable).

For every use the expression is evaluated with the port at 0 and at 1, everything else unknown (three-valued).  A level forced through wires,
registers and submodules is followed to the `if` it decides; the branch taken must load constants only, the other one must not.  So
`if (!r) q <= d; else q <= 0;` is active-high here.  A module with `ifdef` is read twice, with nothing and with
everything defined, or in the variants the caller names; the results are united.  Not modelled: parameter values, x/z, delays."""
import re

TOK = re.compile(r'''\\\S+|`\w+|"(?:[^"\\]|\\.)*"|\d*'[sS]?[bBoOdDhH]\s*[0-9a-fA-FxXzZ?_]+|'[01xXzZ]|\d[\d_.]*|[A-Za-z_$][\w$]*(?:\.[A-Za-z_]\w*)*'''
                 r'''|<<<|>>>|===|!==|==\?|!=\?|<=|>=|==|!=|&&|\|\||<<|>>|~&|~\||~\^|\^~|\+:|-:|::|\+\+|--|[-+*/%&|^]=|\S''')
OPEN, SHUT = {'(': ')', '[': ']', '{': '}'}, {')', ']', '}'}
DECL = {'input', 'output', 'inout', 'wire', 'logic', 'reg', 'tri', 'tri0', 'tri1', 'wand', 'wor', 'bit', 'var', 'supply0', 'supply1'}
CONSTDECL = {'localparam', 'parameter', 'genvar', 'integer', 'int', 'specparam', 'real', 'time', 'typedef', 'enum'}
SKIP = {'generate', 'endgenerate', 'begin', 'end', 'else', 'endcase', 'default', ';', 'unique', 'priority'}
GATES = {'and', 'or', 'nand', 'nor', 'xor', 'xnor', 'not', 'buf', 'bufif0', 'bufif1', 'notif0', 'notif1'}
ID = re.compile(r'[A-Za-z_\\][^\s]*$')


class Undecided(Exception):
    pass


def close(t, i):
    """index behind the bracket that closes t[i]"""
    d = 0
    for k in range(i, len(t)):
        d += (t[k] in OPEN) - (t[k] in SHUT)
        if d == 0:
            return k + 1
    raise Undecided('brackets do not close')


def until(t, i, stop):
    while i < len(t) and t[i] not in stop:
        i = close(t, i) if t[i] in OPEN else i + 1
    return i


def split(t, sep=','):
    out, i = [], 0
    while i <= len(t):
        j = until(t, i, (sep,))
        out.append(t[i:j])
        i = j + 1
    return out


TEST = re.compile(r'`(?:ifdef|ifndef|elsif)\s+(\w+)')


def derived(text, names):
    """names plus those the text itself defines when exactly these are given"""
    names, on = set(names), []
    for m in re.finditer(r'`(ifdef|ifndef|elsif)\s+(\w+)|`(else|endif)\b|`(define|undef)\s+(\w+)', text):
        w = m[1] or m[3]
        if w in ('ifdef', 'ifndef'):
            now = (m[2] in names) != (w == 'ifndef')
            on.append([now, now])
        elif w and on:
            if w == 'endif':
                on.pop()
            else:
                now = not on[-1][1] and (w == 'else' or m[2] in names)
                on[-1] = [now, on[-1][1] or now]
        elif m[4] and all(x[0] for x in on):
            (names.add if m[4] == 'define' else names.discard)(m[5])
    return names


def prepare(text, mode):
    """text without compiler directives, with nothing (0) or everything (1) defined.  A macro with MUT in its name builds a planted fault for
    a bench: never defined.  A set of names as mode: exactly these are defined"""
    text = re.sub(r'`define\b(?:[^\n]*\\\n)*[^\n]*|`(?:include|timescale|default_nettype|undef|line|pragma)\b[^\n]*', ' ', text)
    out, on, k = [], [], 0
    for m in re.finditer(r'`(ifdef|ifndef|elsif)\s+(\w+)|`(else|endif|resetall|celldefine|endcelldefine)\b', text):
        if all(x[0] for x in on):
            out.append(text[k:m.start()])
        k = m.end()
        w = m[1] or m[3]
        if w in ('ifdef', 'ifndef', 'elsif'):
            d = m[2] in mode if isinstance(mode, (set, frozenset)) else 0 if 'MUT' in m[2] else mode
            now = bool(d) != (w == 'ifndef')
            if w == 'elsif' and on:
                on[-1] = [now and not on[-1][1], on[-1][1] or now]
            else:
                on.append([now, now])
        elif w == 'else' and on:
            on[-1] = [not on[-1][1], True]
        elif w == 'endif' and on:
            on.pop()
        out.append(' ')
    return re.sub(r'`\w*MUT\w*', ' ', ''.join(out) + (text[k:] if all(x[0] for x in on) else ''))


class Bus(Undecided):
    """the signal is one bit among others: where it goes is known by name only"""


class Module:
    """assignments, always blocks and instances of one module, by the names they read"""

    def __init__(self, text, variants=None):
        self.const, self.wide, self.dir, self.by = set(), set(), {}, {}
        self.wires, self.regs = {}, set()
        for p in dict.fromkeys((prepare(text, 0), prepare(text, 1)) if variants is None else [prepare(text, v) for v in variants]):
            self.body(TOK.findall(p))
        more = True
        while more:                                                        # a wire that only ever gets constants is one
            more = {n for n, r in self.wires.items() if n not in self.const and n not in self.regs and self.dir.get(n) != 'input'
                    and all(self.fixed(x) for x in r) and not any(k[0] == 'inst' for k in self.by.get(n, []))}
            self.const |= more

    def fixed(self, toks):
        return all(x in self.const or x.isupper() or x == 'default' or '::' in toks for x in toks if ID.match(x) and x[0] != '$')

    def body(self, t):
        i = until(t, 0, (';',))
        for k in range(i):                                                 # header: parameters and ports
            if t[k] in ('parameter', 'localparam'):
                j = k + 1
                while j < i and t[j] not in ('=', ',', ')'):
                    j = close(t, j) if t[j] in OPEN else j + 1
                self.const.add(t[j - 1])
        h = 0
        while h < i and t[h] != '(' or h < i and t[h - 1] == '#':
            h = close(t, h) if t[h] == '(' else h + 1
        if h < i:
            d = None
            for x in split(t[h + 1:close(t, h) - 1]):
                d = self.declare(x, d)
        i += 1
        while i < len(t):
            i = self.item(t, i)

    def declare(self, x, before=None):
        """one declarator; -> (direction, wide) that a following one without a keyword inherits"""
        x = x[:until(x, 0, ('=',))]
        words = [w for w in x if w in DECL]
        names, dims, k = [], [], 0
        while k < len(x):
            if x[k] == '[':
                e = close(x, k)
                dims.append((x[k:e], bool(names)))
                k = e
                continue
            if x[k] not in DECL and x[k] not in ('signed', 'unsigned') and ID.match(x[k]):
                names.append(x[k])
            k += 1
        if not names:
            return before
        wide = any(d[1:-1] != ['0', ':', '0'] for d, _ in dims)
        if not words and before and not dims:
            words, wide = [before[0]] if before[0] else [], before[1]
        way = next((w for w in words if w in ('input', 'output', 'inout')), None)
        n = names[-1]
        if way:
            self.dir[n] = way
        if wide:
            self.wide.add(n)
        return way, wide

    def add(self, kind, names, *data):
        rec = (kind, *data)
        for n in {x for x in names if ID.match(x)}:
            self.by.setdefault(n, []).append(rec)

    def item(self, t, i):
        x = t[i]
        if x in SKIP:
            return i + 1
        if x == ':':
            return i + 2 if i + 1 < len(t) and ID.match(t[i + 1]) and t[i + 1] not in SKIP and t[i + 2:i + 3] not in (['#'], ['(']) and t[i - 1] in ('begin', 'end') else i + 1
        if x in ('if', 'for', 'case', 'casez', 'casex'):
            j = close(t, i + 1)
            c = t[i + 2:j - 1]
            if x == 'for':
                self.const |= {c[k - 1] for k in range(1, len(c)) if c[k] == '='}
            self.add('other', c, f'generate {x}')
            return j
        if x in ('always', 'always_ff', 'always_comb', 'always_latch', 'initial', 'final'):
            i, sens = i + 1, []
            if t[i:i + 1] == ['@']:
                j = close(t, i + 1) if t[i + 1] == '(' else i + 2
                sens, i = t[i + 1:j], j
            elif t[i:i + 1] == ['#']:
                i += 2
            j, body = self.statement(t, i)
            if x not in ('initial', 'final'):
                self.add('always', set(sens) | set(t[i:j]), sens, body)
            return j
        if x in ('function', 'task'):
            j = i
            while t[j] != 'end' + x:
                j += 1
            k = until(t, i, ('(', ';'))
            self.const.add(t[k - 1])
            self.add('other', t[k:j], x)
            return j + 1
        if x in ('assert', 'assume', 'cover', 'property', 'sequence', 'import', 'export', 'modport', 'timeunit', 'timeprecision') or x[0] == '$':
            if x in ('property', 'sequence'):
                while t[i] != 'end' + x:
                    i += 1
                return i + 1
            return until(t, i, (';',)) + 1
        j = until(t, i, (';',))
        s = t[i:j]
        if x in CONSTDECL:
            for p in split(s):
                p = p[:until(p, 0, ('=',))]
                n = [y for y in p if ID.match(y)]
                self.const |= set(n[-1:])
            if 'enum' in s:
                self.const |= set(s)
        elif x == 'assign':
            s = s[1:]
            if s[:1] == ['#']:
                s = s[close(s, 1):] if s[1] == '(' else s[2:]
            for a in split(s):
                self.assign(a)
        elif x in DECL:
            d = None
            for a in split(s):
                d = self.declare(a, d)
                if until(a, 0, ('=',)) < len(a):
                    k = until(a, 0, ('=',))
                    n = [y for y in a[:k] if ID.match(y) and y not in DECL]
                    self.add('assign', a[k + 1:], n[-1:], a[k + 1:])
                    self.wires.setdefault(n[-1], []).append(a[k + 1:])
        elif x in GATES or not ID.match(x) and x[0] != '`' or x == 'defparam':
            self.add('other', s, x)
        else:
            self.instance(s)
        return j + 1

    def assign(self, a):
        k = until(a, 0, ('=',))
        self.add('assign', a[k + 1:], a[:k], a[k + 1:])
        for n in a[:1] if a[0] != '{' else [x for x in a[:k] if ID.match(x)]:
            self.wires.setdefault(n, []).append(a[k + 1:])

    def instance(self, s):
        mod, k = s[0], 1
        if s[k:k + 1] == ['#']:
            k = close(s, k + 1) if s[k + 1] == '(' else k + 2
        elif s[k:k + 1] and s[k][0] == '`':
            k += 1                                                         # a macro for the parameters; those are not modelled anyway
        for u in split(s[k:]):
            p = until(u, 0, ('(',))
            if not u or p >= len(u) or not ID.match(u[0]):
                self.add('other', s, f'statement {mod}')
                return
            con, names = {}, set()
            for k, c in enumerate(split(u[p + 1:close(u, p) - 1])):
                if c[:1] != ['.']:
                    if c:
                        con[k] = c                                         # by position
                        names |= set(c)
                    continue
                if c[1:2] == ['*']:
                    con['*'] = []
                    continue
                e = c[3:-1] if len(c) > 2 else c[1:2]
                con[c[1]] = e
                names |= set(e)
            self.add('inst', names, mod, con)
            if '*' in con:
                self.by.setdefault('*', []).append(('inst', mod, con))

    def statement(self, t, i):
        """-> (index behind it, tree)"""
        x = t[i]
        if x in ('unique', 'priority', 'unique0'):
            return self.statement(t, i + 1)
        if x == ';':
            return i + 1, ('block', [])
        if x == '#':
            return self.statement(t, close(t, i + 1) if t[i + 1] == '(' else i + 2)
        if x == '@':
            return self.statement(t, close(t, i + 1) if t[i + 1] == '(' else i + 2)
        if x == 'begin':
            i, out = i + 1, []
            if t[i] == ':':
                i += 2
            while t[i] != 'end':
                i, s = self.statement(t, i)
                out.append(s)
            i += 1
            return (i + 2 if t[i:i + 1] == [':'] else i), ('block', out)
        if x == 'if':
            j = close(t, i + 1)
            c = t[i + 2:j - 1]
            j, a = self.statement(t, j)
            b = ('block', [])
            if t[j:j + 1] == ['else']:
                j, b = self.statement(t, j + 1)
            return j, ('if', c, a, b)
        if x in ('for', 'while', 'repeat', 'foreach'):
            j = close(t, i + 1)
            c = t[i + 2:j - 1]
            self.const |= {c[k - 1] for k in range(1, len(c)) if c[k] == '='}
            j, b = self.statement(t, j)
            return j, ('loop', c, b)
        if x in ('case', 'casez', 'casex'):
            j = close(t, i + 1)
            c, out = t[i + 2:j - 1], []
            while t[j] != 'endcase':
                k = until(t, j, (':', 'default'))
                k = k + 1 if t[k] == ':' else k + 1 + (t[k + 1] == ':')
                j, b = self.statement(t, k)
                out.append(b)
            return j + 1, ('case', c, out)
        j = until(t, i, (';',))
        s = t[i:j]
        if x in CONSTDECL or x in DECL or x == 'automatic':
            if x in ('integer', 'int', 'genvar'):
                self.const |= {y for y in s if ID.match(y)}
                return j + 1, ('block', [])
            return j + 1, ('other', s)
        if x[0] == '$' or x in ('assert', 'disable'):
            return j + 1, ('block', [])
        k = until(s, 0, ('<=', '='))
        if k < len(s):
            r = s[k + 1:]
            self.regs |= {x for x in s[:k] if ID.match(x)}
            return j + 1, ('set', s[:k], r[2:] if r[:1] == ['#'] and r[1:2] != ['('] else r[close(r, 1):] if r[:1] == ['#'] else r)
        return j + 1, ('other', s)


LEVEL = [('||',), ('&&',), ('|', '~|'), ('^', '~^', '^~'), ('&', '~&'), ('==', '!=', '===', '!==', '==?', '!=?'), ('<', '<=', '>', '>='),
         ('<<', '>>', '<<<', '>>>'), ('+', '-'), ('*', '/', '%')]


class Eval:
    """value of an expression with `name` at level v: 0, 1 or None (depends on others).  0 / 1 mean all bits."""

    def __init__(self, mod, toks, name, v, own=None):
        self.m, self.t, self.i, self.n, self.v, self.own = mod, toks, 0, name, v, own
        self.val = self.ternary()
        if self.i < len(self.t):
            raise Undecided('expression ' + ' '.join(toks)[:60])

    def has(self, a, b):
        return self.n in self.t[a:b]

    def fixed(self, a, b):
        """only parameters and numbers, at least one parameter"""
        n = [x for x in self.t[a:b] if ID.match(x)]
        return bool(n) and all(x in self.m.const or x.isupper() for x in n)

    def ternary(self):
        a = self.i
        c = self.binary(0)
        if self.t[self.i:self.i + 1] != ['?']:
            return c
        q = self.i
        self.i += 1
        x0 = self.i
        x = self.ternary()
        x1 = self.i
        if self.t[self.i:self.i + 1] != [':']:
            raise Undecided('expression ' + ' '.join(self.t)[:60])
        self.i += 1
        y = self.ternary()
        if c is not None:
            return x if c else y
        if x == y:
            return x
        if self.fixed(a, q) and self.has(x0, x1) != self.has(x1, self.i):   # a parameter chooses between the signal and something else
            return x if self.has(x0, x1) else y
        if self.fixed(a, q) and self.has(x0, x1):
            self.stop(a)                                                   # a parameter chooses the polarity
        return None

    def binary(self, k):
        if k == len(LEVEL):
            return self.unary()
        a = self.i
        x = self.binary(k + 1)
        while self.i < len(self.t) and self.t[self.i] in LEVEL[k]:
            op, m = self.t[self.i], self.i
            self.i += 1
            y = self.binary(k + 1)
            px, py = self.has(a, m), self.has(m + 1, self.i)
            if op in ('&&', '&', '||', '|'):
                z = 0 if op[0] == '&' else 1
                if x == z or y == z:
                    x = z
                elif x is not None and y is not None:
                    x = 1 - z
                elif px and not py and self.fixed(m + 1, self.i):
                    pass
                elif py and not px and self.fixed(a, m):
                    x = y
                else:
                    x = None
            elif not (px or py):
                x = None
            elif op in ('==', '!=', '===', '!=='):
                num = self.t[m + 1:self.i] if px else self.t[a:m]
                sig = self.t[a:m] if px else self.t[m + 1:self.i]
                s = x if px else y
                if px and py or len(num) != 1 or not re.fullmatch(r"(?:1?'[sS]?[bBhHdD]|')?[01]|\d+'[sS]?[bBhHdD]0+", num[0]):
                    if any(ID.match(w) for w in num):
                        x = None if not self.fixed(0, 0) and not all(w in self.m.const or w.isupper() for w in num if ID.match(w)) else self.stop(a)
                        continue
                    self.stop(a)
                n = int(num[0][-1])
                if '~' in sig and not num[0].startswith("1'") or n and self.n in self.m.wide:
                    self.stop(a)                                           # ~r == 0 is never true: ~ works on 32 bits there
                x = None if s is None else int((s == n) == (op in ('==', '===')))
            elif op in ('^', '~^', '^~', '~&', '~|'):
                self.stop(a)
            else:
                x = None                                                   # arithmetic: data
        return x

    def stop(self, a):
        raise Undecided('expression ' + ' '.join(self.t[a:])[:60])

    def unary(self):
        if self.i >= len(self.t):
            raise Undecided('expression ends early')
        x = self.t[self.i]
        if x in ('!', '~', '~&', '~|'):
            self.i += 1
            v = self.unary()
            return None if v is None else 1 - v
        if x in ('&', '|', '+'):
            self.i += 1
            return self.unary()
        if x in ('-', '^', '~^', '^~'):
            a = self.i
            self.i += 1
            self.unary()
            return self.stop(a) if self.has(a, self.i) else None
        a = self.i
        if x == '(':
            e = close(self.t, a)
            v = Eval(self.m, self.t[a + 1:e - 1], self.n, self.v, self.own).val
            self.i = e
        elif x == '{':
            e = close(self.t, a)
            self.i = e
            inner = self.t[a + 1:e - 1]
            if not self.has(a, e):
                v = None
            else:
                k = until(inner, 0, ('{',))
                if 0 < k < len(inner) and close(inner, k) == len(inner) and len(split(inner)) == 1:
                    if self.n in inner[:k]:
                        self.stop(a)
                    inner = inner[k + 1:-1]
                vals = {Eval(self.m, p, self.n, self.v).val if self.n in p else 'other' for p in split(inner)
                        if self.own is None or p[:1] != [self.own]}         # a shift register: its own older bits carry the same signal
                if len(vals) > 1 and 'other' in vals or len(vals) != 1:
                    raise Bus('one bit of a bus ' + ' '.join(self.t[a:e])[:60])
                v = vals.pop()
        elif x == self.n:
            self.i += 1
            v = self.v
        else:
            self.i += 1
            v = None
            if re.fullmatch(r"(?:\d*'[sS]?[bBhHdDoO]\s*|')?[0_]+", x):
                v = 0
            elif re.fullmatch(r"(?:1'[sS]?[bBhHdD]|')?1", x):
                v = 1
            if self.t[self.i:self.i + 1] == ['::']:
                self.i += 2
        while self.i < len(self.t) and self.t[self.i] in ('[', '(', "'"):
            if self.t[self.i] == "'":
                self.i += 1
                continue
            e = close(self.t, self.i)
            if self.has(self.i, e):
                if self.t[self.i] == '(' and x not in ('$signed', '$unsigned'):
                    raise Undecided(f'function or cast {x}')
                v = Eval(self.m, self.t[self.i + 1:e - 1], self.n, self.v).val if x in ('$signed', '$unsigned') else None
            self.i = e
        return v


def leaves(s):
    if s[0] == 'set':
        yield s
    elif s[0] == 'other':
        yield ('set', s[1], ['?'])
    elif s[0] == 'if':
        yield from leaves(s[2])
        yield from leaves(s[3])
    elif s[0] == 'loop':
        yield from leaves(s[2])
    else:
        for x in s[1] if s[0] == 'block' else s[2]:
            yield from leaves(x)


class Reader:
    LIB = re.compile(r'\w+_ASAP7_75t_\w+')

    def __init__(self, get, macros=None, variants=None):
        self.get, self.macros, self.variants, self.mod, self.memo = get, macros or {}, variants, {}, {}

    def module(self, name):
        if name not in self.mod:
            t = self.get(name)
            try:
                self.mod[name] = Module(t, self.variants and self.variants(name)) if t else None
            except (Undecided, IndexError) as e:
                self.mod[name] = f'{name}: not parsed ({e})'
        return self.mod[name]

    def port(self, module, port):
        return {x for x in self.uses(module, port, ())[0] if not (isinstance(x, tuple) and x[0] == 'out')}

    def lib(self, cell, port):
        """evidence and [(level, output, level)] of a library cell's input"""
        if port in ('RESETN', 'SETN'):
            return {0, 'edge'}, []
        if port in ('CLK', 'ENA', 'SE'):
            return set(), []
        if cell.startswith(('DFF', 'DLL', 'DHL', 'SDF')) and port == 'D':
            return set(), [(v, o, v ^ (o == 'QN')) for v in (0, 1) for o in ('Q', 'QN')]
        for rx, fl in ((r'(BUF|HB)\w+', [(0, 0), (1, 1)]), (r'(INV|CKINV)\w+', [(0, 1), (1, 0)]), (r'AND\d\w+', [(0, 0)]), (r'OR\d\w+', [(1, 1)]),
                       (r'NAND\d\w+', [(0, 1)]), (r'NOR\d\w+', [(1, 0)])):
            if re.fullmatch(rx, cell):
                return set(), [(v, 'Y', w) for v, w in fl]
        return {('u', f'library cell {cell.split("_")[0]}.{port}')}, []

    def uses(self, module, name, seen):
        """-> (result, smallest depth of a loop it was cut at)"""
        key = (module, name)
        if key in self.memo:
            return self.memo[key], 999
        if key in seen:
            return set(), seen.index(key)
        if self.LIB.fullmatch(module):
            got, f = self.lib(module, name)
            return got | {('out', *x) for x in f}, 999
        m = self.module(module)
        if isinstance(m, Module) and not seen and name not in m.dir:
            return {('u', f'the text of {module} has no port {name}')}, 999
        if m is None:
            return {('u', f'no source of {module}')}, 999
        if isinstance(m, str):
            return {('u', m)}, 999
        depth, cut, out, flow = len(seen), 999, set(), set()
        seen = (*seen, key)
        if depth and m.dir.get(name) == 'output':
            out |= {('out', v, name, v) for v in (0, 1)}
        if depth > 60:
            return {('u', f'deeper than 60 levels in {module}')}, 999
        recs = m.by.get(name, [])
        if m.dir.get(name) == 'input':
            recs = recs + [r for r in m.by.get('*', []) if r not in recs]
        for r in recs:
            try:
                if r[0] == 'other':
                    raise Undecided(r[1])
                if r[0] == 'assign':
                    flow |= self.carried(m, r[1], r[2], name)
                elif r[0] == 'always':
                    a, b = self.always(m, r[1], r[2], name)
                    out |= a
                    flow |= b
                else:
                    cut = min(cut, self.instance(m, r[1], r[2], name, seen, out, flow))
            except Undecided as e:
                out.add(('u', f'{module}.{name}: {e}'))
        by = {}
        for v, t, w in flow:
            if t != name:
                by.setdefault(t, set()).add((v, w))
        for t, vw in by.items():
            got, c = self.uses(module, t, seen)
            cut = min(cut, c)
            out |= self.through(got, vw)
        if cut >= depth:
            self.memo[key] = out
            cut = 999
        return out, cut

    @staticmethod
    def level(m, e, name, v, own=None):
        """forced value, None, or '?' when the signal is one bit of a bus"""
        try:
            return Eval(m, e, name, v, own).val
        except Bus:
            return '?'

    @staticmethod
    def through(got, vw):
        """what the levels (v of the source forces w of the target) make of the target's result"""
        out = set()
        bus = any(w == '?' for _, w in vw)
        for x in got:
            if x in (0, 1):
                if bus:
                    out.add(('u', 'one bit of a bus that also resets something'))
                out |= {v for v, w in vw if w == x}
            elif x == 'edge' or x[0] == 'u':
                out.add(x)
            else:
                out |= {('out', v, x[2], '?' if w == '?' else x[3]) for v, w in vw if w in (x[1], '?')}
        return out if out - {'edge'} else set()

    def carried(self, m, lhs, rhs, name):
        """an assignment -> {(level of name, target, forced level of target)}"""
        if name not in rhs or lhs[:1] == [name]:
            return set()
        if lhs[:1] == ['{'] and rhs[:1] == ['{'] and close(rhs, 0) == len(rhs):
            a, b = split(lhs[1:close(lhs, 0) - 1]), split(rhs[1:-1])
            if len(a) == len(b):
                return set().union(*(self.carried(m, x, y, name) for x, y in zip(a, b)))
        if not lhs or not ID.match(lhs[0]):
            raise Undecided('assignment to ' + ' '.join(lhs)[:40])
        out = set()
        for v in (0, 1):
            w = self.level(m, rhs, name, v, lhs[0])
            if w is not None:
                out.add((v, lhs[0], w))
        return out if len({w for _, _, w in out}) == len(out) or (0, lhs[0], '?') in out else set()    # the same value at both levels: independent

    def constant(self, m, s):
        """'const', 'data', 'mixed' or 'empty'"""
        kinds = set()
        for _, _, r in leaves(s):
            kinds.add('const' if '?' not in r[:1] and m.fixed(r) else 'data')
        return 'empty' if not kinds else kinds.pop() if len(kinds) == 1 else 'mixed'

    def names(self, s, out):
        """every token of a statement tree"""
        for x in s[1:]:
            for y in x if isinstance(x, list) else [x]:
                self.names(y, out) if isinstance(y, tuple) else out.add(y)

    def always(self, m, sens, body, name):
        out, flow, edges = set(), set(), set()
        for k, x in enumerate(sens):
            if x == name:
                edges |= {sens[k - 1]} & {'negedge', 'posedge'}
                if k > 1 and sens[k - 2][0] == '`':
                    d = self.macros.get(sens[k - 2][1:], {'?'})
                    if not d <= {'', 'or negedge'}:
                        raise Undecided(f'macro {sens[k - 2]}')
                    if 'or negedge' in d:
                        edges.add('negedge')
        if edges:
            read = set()
            self.names(body, read)
            idle = {sens[k + 1] for k, x in enumerate(sens[:-1]) if x in ('negedge', 'posedge') and sens[k + 1] not in read}
            if idle == {name}:
                return out, flow                                           # the one edge the body does not test: the clock

        def walk(s):
            if s[0] == 'set':
                flow.update(self.carried(m, s[1], s[2], name))
            elif s[0] == 'other':
                if name in s[1]:
                    raise Undecided(' '.join(s[1])[:50])
            elif s[0] == 'loop':
                if name in s[1]:
                    raise Undecided('loop limit')
                walk(s[2])
            elif s[0] == 'case':
                if name in s[1]:
                    raise Undecided('case ( ' + ' '.join(s[1])[:40])
                for x in s[2]:
                    walk(x)
            elif s[0] == 'block':
                for x in s[1]:
                    walk(x)
            else:
                if name in s[1]:
                    c = [Eval(m, s[1], name, v).val for v in (0, 1)]
                    kind = self.constant(m, s[2]), self.constant(m, s[3])  # taken when true, when false
                    text, got = 'if ( ' + ' '.join(s[1])[:40] + ' )', set()
                    side = [None if x is None else 1 - x for x in c]       # branch at level 0, at level 1
                    for v in (0, 1):
                        if side[v] is None or side[v] == side[1 - v]:
                            continue
                        if kind[side[v]] == 'const' and (kind[1 - side[v]] != 'const' or edges == {('negedge', 'posedge')[v]} and side[v] == 0):
                            got.add(v)
                    if not got and side[0] != side[1]:
                        if kind == ('const', 'const'):
                            for v in (0, 1):                               # both load constants: the target follows the signal
                                if side[v] is None:
                                    raise Undecided(text + ' loads constants on both sides')
                                for _, a, b in leaves(s[2 + side[v]]):
                                    e = Eval(m, b, name, v).val
                                    if e is None or not ID.match(a[0]):
                                        raise Undecided(text + ' loads constants on both sides')
                                    flow.add((v, a[0], e))
                        elif 'empty' not in kind:
                            raise Undecided(text + ' is a gated reset or does not load constants only')
                    out.update(got)
                walk(s[2])
                walk(s[3])

        walk(body)
        if edges:
            want = {0} if edges == {'negedge'} else {1} if edges == {'posedge'} else None
            if out != want:
                raise Undecided(f'{" and ".join(sorted(edges))} {name}, but its if says {sorted(out) or "nothing"}')
            out.add('edge')
        return out, flow

    def instance(self, m, mod, con, name, seen, out, flow):
        cut = 999
        con, c = dict(con), self.module(mod) if mod[0] != '`' else None
        if isinstance(c, Module):
            con = {(list(c.dir)[p] if isinstance(p, int) and p < len(c.dir) else p): e for p, e in con.items()}
        if '*' in con:
            c = self.module(mod)
            if not isinstance(c, Module):
                raise Undecided(f'.* of {mod}')
            for p in c.dir:
                con.setdefault(p, [p])
        lib = bool(self.LIB.fullmatch(mod))
        kids = [mod] if mod[0] != '`' else sorted(self.macros.get(mod[1:], ()))
        if not kids or not all(ID.match(k) for k in kids):
            raise Undecided(f'module named by macro {mod}')
        for port, e in list(con.items()):
            if name not in e:
                continue
            vw = {(v, w) for v in (0, 1) for w in [self.level(m, e, name, v)] if w is not None}
            if len({w for _, w in vw}) < len(vw) and (0, '?') not in vw:
                continue
            got = set()
            for kid in kids:
                if lib and port in ('Y', 'Q', 'QN', 'GCLK', 'CON', 'SN'):
                    continue                                               # it drives the signal
                c, p = self.module(kid), port
                if isinstance(c, Module):
                    if isinstance(p, int):
                        p = list(c.dir)[p] if p < len(c.dir) else p
                    if p not in c.dir:
                        raise Undecided(f'the text of {kid} has no port {p}')
                    if c.dir[p] == 'output':
                        continue
                a, d = self.uses(kid, p, seen)
                cut = min(cut, d)
                got |= a
            for x in self.through(got, vw):
                if isinstance(x, tuple) and x[0] == 'out':
                    t = con.get(x[2])
                    if t and ID.match(t[0]) and (len(t) == 1 or t[1] == '['):
                        flow.add((x[1], t[0], x[3]))
                    elif t:
                        out.add(('u', f'output {mod}.{x[2]} to {" ".join(t)[:40]}'))
                else:
                    out.add(x)
        return cut
