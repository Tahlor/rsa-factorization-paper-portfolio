# Working Paper

## Independent P219/P241 Verifier

The P254-W01 verifier provides finite appendix-scale evidence for the
multiplier payload/source control boundary. It parses the saved P219 mutation
report and CSV table, the saved P241 guard report, and the P241 mapping CSV
directly, without importing predecessor worker scripts. The verifier
reproduces 160 P219 mutation rows, eight P219 mutation families with 20 rows
each, exact P241 permission counts, and the zero guard counters for inherited
drift, unmapped labels, endpoint promotions without retained endpoint support,
and unsupported multiplier claim promotions.

The claim is limited to the named local artifacts and supports reviewer
confidence in the bookkeeping boundary only. It does not support multiplier
search, certificate discovery, relation generation, factor recovery, public
leakage, asymptotic speed-up, Coppersmith/lattice/GNFS progress, or practical
RSA breakage.
