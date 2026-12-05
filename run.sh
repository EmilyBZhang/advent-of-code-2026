#!/bin/bash

day="${1:-$(date +%-d)}";
if [[ ! "$day" =~ ^([1-9]|1[012])$ ]]; then
    echo "Day must be between 1 and 12 (inclusive)" >&2;
    exit 2;
fi

if [ -t 0 ]; then
    python3 "$day.py" < "$day.in";
else
    python3 "$day.py";
fi
