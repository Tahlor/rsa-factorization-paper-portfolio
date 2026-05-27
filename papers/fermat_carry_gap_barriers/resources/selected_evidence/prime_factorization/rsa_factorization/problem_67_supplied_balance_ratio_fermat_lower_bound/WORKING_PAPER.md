# Working Paper

## Supplied Balance Intervals And Fermat Accounting

The W01 catalogue records finite arithmetic evidence for toy semiprimes where
side information is explicitly supplied as either a rational interval for
`q/p` or a direct interval for `p`. For each row, the artifact computes the
induced factor interval, the induced Fermat success-midpoint interval, the
ceil-square-root start `s`, the exact first offset `A-s`, and a lower-bound
accounting value derived from the midpoint interval.

The checked claim is deliberately narrow: in the 90 generated rows, the true
factor and true success midpoint are contained in the induced intervals, every
row is directly recovered by enumerating the induced supplied `p` interval, and
the generated mismatch flags sum to zero. This supports a finite barrier table,
not a public-`N` factoring method.

The direct enumeration baseline remains the method to beat. The offset columns
explain where Fermat success occurs relative to `ceil_sqrt(N)` under supplied
side information, but W01 does not establish a speed-up over direct use of that
same supplied interval.

Manager closure on 2026-05-22T09:17:33Z treats this as the final P067 result:
the finite table is complete, claim-bounded, and reproducible, while a
successor proof-note task would only repackage the interval-to-midpoint
accounting already recorded in W01.
