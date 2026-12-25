# First-count pin sweep requests

R86 P30. An export with its own passing block-pin evidence can enter the
count before a dedicated pins-only sweep runs. The dedicated sweep worker
consumes PIN-SCAN-WANTED.tsv tuples of die, element and database SHA-256.
On the first successful count publication include every newly counted,
unswept active database in that queue. Reconcile the full current selection
on every publication so a missed request survives and the backlog drains.
Use final database identity after swaps and aliases. Suppress repeated
requests for the same database across counted aliases and earlier pending
requests. Retain all existing gate requests unchanged.

A SHA present in routed_tier.pin_sweep has a result. A nonzero result must
stay visible to the existing short exclusion path. Never request a rescan
to erase it. Skip absent or malformed identifiers and the parked die.
Use the same sweep snapshot for headline coverage and queue requests.
The publisher only requests asynchronous work. The existing sweep driver
must consume this TSV and admit jobs outside the tally lock. No change to
credit, eligibility, sweep results, or admission policy.

Test with temporary publications, including retries, SHA replacement,
aliases, simultaneous counted and held requests, and nonzero results.
