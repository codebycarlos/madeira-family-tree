#!/bin/bash
# year.sh BOOK FIRST LAST : fetch pages through fetch.py
cd "$(dirname "$0")"
for i in $(seq $2 $3); do python3 g.py $1 $i | tail -1 || exit 1; done
