# SSH-CLEAN 12-06 (owner: keep sudo, delete old ssh entries)

Audit reading: SEC-AUDIT.md names neither ssh-config Host blocks nor key-file backups. Its only retired-host items are retired keys inside authorized_keys and their authorized_keys.bak-* copies (rec. 1). Those are out of scope (owner has not approved authorized_keys changes), so I did not touch them. I applied category (a) as defined in the lane brief: retired Host/Hostname blocks and known_hosts lines.

REMOVED (backup <file>.bak-sshclean-1206 for config and known_hosts on every host):
- ~/.ssh/config Host blocks (HostName in retired IP set; no live alias in block): localhost 13 blocks (652->572 lines: ot-agidock128-DELETED, ot-epyc4/5/6/7/8 RETIRED, epyc2/ot-epyc9/dear-crayfish, intel1/ot-gold1/key-cardinal, epyc1/tender-ray, epyc4, epyc5, epyc6 and *-RETIRED); intel2 8 blocks (115->76); epyc7 10 (139->76); epyc8 9 (125->69); epyc9 3 (97->70); epyc10 3 (94->67); epyc13 2 (96->78).
- known_hosts lines for retired IPs/names via ssh-keygen -R (localhost 139->100, intel2 51->30, epyc7 40->22, epyc8 33->19, epyc9 31->19, epyc10 31->19, epyc13 21->15). The ssh-keygen side effect overwrote the older known_hosts.old on each host; the pre-edit copy is known_hosts.bak-sshclean-1206.
- The epyc11 IP (84.32.189.120) is reused by live epyc13, so its known_hosts lines and Host epyc13 blocks were kept.

LEFT, and why:
- authorized_keys and authorized_keys.bak-* (epyc1/11/12, mesh, onboard) on all hosts: owner has not approved; they only hold keys, deleting them is a later owner step.
- Old config.bak-* / known_hosts.bak-* files (names only, pre-existing, no private keys): not key material; left. Can go on request.
- Private keys (id_ed25519 on each host, agidock_ot, id_ed25519_github*, vast_*, personal_sites_deploy) and intel2 id_ed25519_github_epyc1 (epyc1 GitHub key; audit rec. 7 wants it revoked at GitHub first): no stale copy of the fleet key found, nothing deleted. /root/sec-backup-1205 untouched.
- localhost ~/.ssh/cm stale-* mux sockets (Oct), the mux "Host" line listing old ot-* names: harmless, left.
- sudoers, sshd, firewall, xray, queqiaod: untouched.

VERIFIED: ssh hostname from localhost to all 6 live hosts, hub to 5, epyc13 to 3: all OK.
