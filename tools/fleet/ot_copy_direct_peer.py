#!/usr/bin/env python3
"""ot_copy_direct_peer: one end of an ot-copy-par --direct transfer (R34-1209, FLEET).  Run on a fleet host by ot-copy-par over ssh:

    python3 -I -c '<this file>' recv|send        (the config, with the one-transfer key, arrives as ONE JSON line on stdin; never on argv)

TLS 1.2 ECDHE-PSK (ECDHE-PSK-CHACHA20-POLY1305 / AES-GCM): both ends authenticate with a random 256-bit per-transfer key and the traffic is
encrypted with forward secrecy; there are no certificates.  The receiver listens only on one high unprivileged port, bound to its own address,
accepts only the peer's address, and exits when told to ('quit' line on stdin), when idle too long, or at its deadline.  The key is never
printed or logged.  Parts: header >QQQ (file index, offset, length) then the bytes; the receiver answers b'K' after writing them (pwrite on
the pre-sized target).  The sender prints 'DONE <tid>' per part; the receiver prints 'RECV <n parts>' at exit.
"""
import json, os, socket, ssl, struct, sys, threading, time

HDR = struct.Struct(">QQQ")
CIPHERS = "ECDHE-PSK-CHACHA20-POLY1305:ECDHE-PSK-AES128-GCM-SHA256:ECDHE-PSK-AES256-GCM-SHA384"
CH = 4 * 1024 * 1024


def ctx(server, key, ident):
    c = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER if server else ssl.PROTOCOL_TLS_CLIENT)
    c.minimum_version = c.maximum_version = ssl.TLSVersion.TLSv1_2
    c.set_ciphers(CIPHERS)
    if server:
        c.verify_mode = ssl.CERT_NONE
        c.set_psk_server_callback(lambda i: key if i == ident else b"\0" * 32, identity_hint=None)
    else:
        c.check_hostname = False
        c.verify_mode = ssl.CERT_NONE
        c.set_psk_client_callback(lambda hint: (ident, key))
    return c


def recvn(s, n):
    b = bytearray()
    while len(b) < n:
        d = s.recv(min(CH, n - len(b)))
        if not d:
            raise EOFError
        b += d
    return bytes(b)


def recv_role(cfg):
    key = bytes.fromhex(cfg["key"]); ident = cfg["ident"]
    files = cfg["files"]
    fds = {}
    c = ctx(True, key, ident)
    srv = socket.socket()
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    try:
        srv.bind((cfg["bind"], cfg["port"]))
    except OSError:
        srv.bind(("0.0.0.0", cfg["port"]))      # own address not bindable (NAT): the peer-address filter below still applies
    srv.listen(64)
    srv.settimeout(1.0)
    state = {"parts": 0, "last": time.time(), "quit": False}
    lock = threading.Lock()
    deadline = time.time() + cfg.get("deadline", 6 * 3600)

    def conn(raw):
        try:
            s = c.wrap_socket(raw, server_side=True)
        except Exception:
            raw.close()
            return
        try:
            while True:
                try:
                    fi, off, ln = HDR.unpack(recvn(s, HDR.size))
                except EOFError:
                    return
                if fi == 0xFFFFFFFFFFFFFFFF:
                    return
                with lock:
                    if fi not in fds:
                        fds[fi] = os.open(files[fi], os.O_WRONLY)
                    fd = fds[fi]
                got = 0
                while got < ln:
                    d = s.recv(min(CH, ln - got))
                    if not d:
                        return
                    os.pwrite(fd, d, off + got)
                    got += len(d)
                s.sendall(b"K")
                with lock:
                    state["parts"] += 1
                    state["last"] = time.time()
        except Exception:
            pass
        finally:
            try:
                s.close()
            except Exception:
                pass

    def stdin_watch():
        for ln in sys.stdin:
            if ln.strip() == "quit":
                break
        state["quit"] = True

    threading.Thread(target=stdin_watch, daemon=True).start()
    print("LISTEN", cfg["port"], flush=True)
    while not state["quit"] and time.time() < deadline and time.time() - state["last"] < cfg.get("idle", 180):
        try:
            raw, addr = srv.accept()
        except socket.timeout:
            continue
        if addr[0] != cfg["peer"]:
            raw.close()
            continue
        state["last"] = time.time()
        threading.Thread(target=conn, args=(raw,), daemon=True).start()
    srv.close()
    for fd in fds.values():
        os.fsync(fd) if cfg.get("fsync", True) else None
        os.close(fd)
    print("RECV", state["parts"], flush=True)


def send_role(cfg):
    key = bytes.fromhex(cfg["key"]); ident = cfg["ident"]
    parts = cfg["parts"]       # [{tid, src, fi, off, len}]
    c = ctx(False, key, ident)
    q = list(parts); lock = threading.Lock(); fails = []

    def worker():
        s = None
        fh = {}
        while True:
            with lock:
                if not q:
                    break
                p = q.pop()
            ok = False
            for attempt in range(4):
                try:
                    if s is None:
                        raw = socket.create_connection((cfg["host"], cfg["port"]), timeout=60)
                        s = c.wrap_socket(raw, server_hostname=None)
                        s.settimeout(300)
                    f = fh.get(p["src"]) or fh.setdefault(p["src"], open(p["src"], "rb", buffering=0))
                    s.sendall(HDR.pack(p["fi"], p["off"], p["len"]))
                    sent = 0
                    while sent < p["len"]:
                        d = os.pread(f.fileno(), min(CH, p["len"] - sent), p["off"] + sent)
                        if not d:
                            raise EOFError("short source")
                        s.sendall(d)
                        sent += len(d)
                    if recvn(s, 1) != b"K":
                        raise IOError("no ack")
                    ok = True
                    break
                except Exception:
                    try:
                        s and s.close()
                    except Exception:
                        pass
                    s = None
                    time.sleep(1 + 2 * attempt)
            if ok:
                print("DONE", p["tid"], flush=True)
            else:
                with lock:
                    fails.append(p["tid"])
        if s is not None:
            try:
                s.sendall(HDR.pack(0xFFFFFFFFFFFFFFFF, 0, 0)); s.close()
            except Exception:
                pass

    th = []
    for i in range(cfg["n"]):
        t = threading.Thread(target=worker); t.start(); th.append(t); time.sleep(0.15)
    for t in th:
        t.join()
    print("SEND-END failed=%d" % len(fails), flush=True)
    sys.exit(1 if fails else 0)


def serve_role(cfg):
    """pull mode, source side: listens, answers (fi, off, len) requests with the bytes (the connector is the destination host)"""
    key = bytes.fromhex(cfg["key"]); ident = cfg["ident"]
    c = ctx(True, key, ident)
    srv = socket.socket(); srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    try:
        srv.bind((cfg["bind"], cfg["port"]))
    except OSError:
        srv.bind(("0.0.0.0", cfg["port"]))
    srv.listen(64); srv.settimeout(1.0)
    state = {"last": time.time(), "quit": False}
    deadline = time.time() + cfg.get("deadline", 6 * 3600)

    def conn(raw):
        try:
            s = c.wrap_socket(raw, server_side=True)
        except Exception:
            raw.close(); return
        fds = {}
        try:
            while True:
                fi, off, ln = HDR.unpack(recvn(s, HDR.size))
                if fi == 0xFFFFFFFFFFFFFFFF:
                    return
                if fi not in fds:
                    fds[fi] = os.open(cfg["files"][fi], os.O_RDONLY)
                sent = 0
                while sent < ln:
                    d = os.pread(fds[fi], min(CH, ln - sent), off + sent)
                    if not d:
                        return
                    s.sendall(d); sent += len(d)
                state["last"] = time.time()
        except Exception:
            pass
        finally:
            for fd in fds.values():
                os.close(fd)
            try:
                s.close()
            except Exception:
                pass

    def stdin_watch():
        for ln in sys.stdin:
            if ln.strip() == "quit":
                break
        state["quit"] = True

    threading.Thread(target=stdin_watch, daemon=True).start()
    print("LISTEN", cfg["port"], flush=True)
    while not state["quit"] and time.time() < deadline and time.time() - state["last"] < cfg.get("idle", 180):
        try:
            raw, addr = srv.accept()
        except socket.timeout:
            continue
        if addr[0] != cfg["peer"]:
            raw.close(); continue
        state["last"] = time.time()
        threading.Thread(target=conn, args=(raw,), daemon=True).start()
    srv.close()
    print("SERVE-END", flush=True)


def fetch_role(cfg):
    """pull mode, destination side: connects to the serving source, requests each part, writes it with pwrite; prints DONE <tid>"""
    key = bytes.fromhex(cfg["key"]); ident = cfg["ident"]
    c = ctx(False, key, ident)
    q = list(cfg["parts"]); lock = threading.Lock(); fails = []

    def worker():
        s = None; fds = {}
        while True:
            with lock:
                if not q:
                    break
                p = q.pop()
            ok = False
            for attempt in range(4):
                try:
                    if s is None:
                        raw = socket.create_connection((cfg["host"], cfg["port"]), timeout=60)
                        s = c.wrap_socket(raw, server_hostname=None); s.settimeout(300)
                    if p["dst"] not in fds:
                        fds[p["dst"]] = os.open(p["dst"], os.O_WRONLY)
                    s.sendall(HDR.pack(p["fi"], p["off"], p["len"]))
                    got = 0
                    while got < p["len"]:
                        d = s.recv(min(CH, p["len"] - got))
                        if not d:
                            raise EOFError
                        os.pwrite(fds[p["dst"]], d, p["off"] + got); got += len(d)
                    ok = True
                    break
                except Exception:
                    try:
                        s and s.close()
                    except Exception:
                        pass
                    s = None; time.sleep(1 + 2 * attempt)
            if ok:
                print("DONE", p["tid"], flush=True)
            else:
                with lock:
                    fails.append(p["tid"])
        if s is not None:
            try:
                s.sendall(HDR.pack(0xFFFFFFFFFFFFFFFF, 0, 0)); s.close()
            except Exception:
                pass
        for fd in fds.values():
            os.close(fd)

    th = []
    for i in range(cfg["n"]):
        t = threading.Thread(target=worker); t.start(); th.append(t); time.sleep(0.15)
    for t in th:
        t.join()
    print("FETCH-END failed=%d" % len(fails), flush=True)
    sys.exit(1 if fails else 0)


def main(role):
    cfg = json.loads(sys.stdin.readline())
    {"recv": recv_role, "send": send_role, "serve": serve_role, "fetch": fetch_role}[role](cfg)


if __name__ == "__main__" or True:
    if len(sys.argv) > 1 and sys.argv[1] in ("recv", "send", "serve", "fetch") and "__OT_COPY_NO_MAIN__" not in globals():
        main(sys.argv[1])
