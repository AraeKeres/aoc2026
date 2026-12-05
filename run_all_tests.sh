#!/usr/bin/env sh
status=0
for d in day*/; do
    if [ -f "${d}test_solution.py" ]; then
        echo "== ${d} =="
        python3 -m unittest discover -s "$d" -v || status=1
        echo
    fi
done
exit $status