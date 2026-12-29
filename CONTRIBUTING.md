# Contributing a scheme

Anyone can submit a matrix multiplication scheme. A submission is listed when it passes the exact check and its rank is
at or below the value in `table.md` for its format and coefficient ring.

## What to send

Open an issue or a pull request with:

1. **The scheme file in the full format** (below). For large files, a gzip-compressed file (`.json.gz`) is fine.
2. **Format, rank and ring**: `n1 x n2 x n3`, the number of products, and the coefficient class - `ZT` (coefficients -1, 0, 1),
   `Z` (integers) or `Q` (rationals).
3. **How it was obtained**: the method in a few lines, and every scheme it was built from, with a link.
   If it is a sum, product or other combination of existing schemes, say which ones.
4. **Its licence**: the terms under which you release the file (CC BY 4.0, MIT and Apache-2.0 are all fine), and your name
   as you want it shown. A file can be distributed here only if its terms, and the terms of every scheme it is built from,
   permit redistribution; otherwise it is listed with its rank, recipe and sha256 only (see `REBUILD.md`).

## The full format

A JSON object with the keys

    n : [n1, n2, n3]      A is n1 x n2, B is n2 x n3, C = A*B is n1 x n3
    m : number of products
    u : m rows of length n1*n2, coefficient of A[i][j] at column i*n2+j
    v : m rows of length n2*n3, coefficient of B[j][k] at column j*n3+k
    w : m rows of length n3*n1, coefficient of C[i][k] at column k*n1+i

Entries are JSON integers, or strings `"p/q"` for rationals. No floating point numbers.

## Check it yourself first

    python3 -I check.py your_scheme.json

The file must be reported `VALID`, with the format, rank and ring you state. Only the Python standard library is needed.

## What happens next

* Every submission is checked with `check.py` before it is listed. A file that does not pass is not listed.
* An accepted scheme is added to the build; `table.md` and `table.csv` are regenerated and `verify_all.sh` is run on the result.
  For a derived scheme, send the construction data as well (which published schemes, in which arrangement): it is kept
  under `submissions/` so that the file can be rebuilt from its base files (`tools/rebuild.py`).
* **Credit.** Contributors are credited by name, per entry, in `table.md`, and in `CONTRIBUTORS.md`.
* **Derived improvements are welcome.** A scheme obtained from existing ones by a direct sum, a Kronecker product, a block
  recombination or a similar construction is accepted and listed like any other, with credit to **both** the authors of the
  base schemes and the submitter.
* The table records upper bounds that have an explicit, checked file behind them. Listing a scheme is not a statement
  about optimality or about who found a rank first.

## Reporting a problem

If a file here fails the check on your machine, or an attribution or licence statement is wrong or incomplete,
please open an issue. Corrections to credit are made as soon as they are confirmed.
