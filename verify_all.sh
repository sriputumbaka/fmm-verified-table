#!/bin/sh
# Re-checks every scheme file of the table that is present in schemes/ with the
# exact checker (one process): sha256 of the uncompressed JSON, exact check,
# format, rank and ring against table.csv.  Files that are not distributed
# (REBUILD.md) are counted as "not present" until tools/rebuild.py has built them.
# Add --reference to force the plain triple-loop mode for every file (slower).
cd "$(dirname "$0")" || exit 2
exec python3 -I tools/verify_table.py "$@"
