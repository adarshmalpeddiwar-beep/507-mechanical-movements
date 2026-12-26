#!/bin/bash
# dev/s.sh "nums" phases [CW]  -> /home/claude/work/a.png, one row per movement
cd /home/claude/repo507/dev; NODE_PATH=/opt/node-tools/node_modules CW=${3:-460} node qa.js $1 /home/claude/work/a.png $2 | cut -c1-600 | tail -12
