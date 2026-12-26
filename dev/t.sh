#!/bin/bash
# dev/t.sh nums...  -> rebuild and dense collision check
cd /home/claude/repo507; python3 src/build.py >/tmp/b.log 2>&1; if ! tail -1 /tmp/b.log | grep -q ^ok; then grep -v '^ *at\|^ *~' /tmp/b.log | head -7|cut -c1-300; exit 1; fi; cd cad/gen; for n in "$@"; do python3 chk2.py $n; done
