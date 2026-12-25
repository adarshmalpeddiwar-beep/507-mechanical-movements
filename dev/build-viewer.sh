#!/bin/sh
# bundles src/viewer3.js with three.js into js/viewer3.js (needs: npm i three esbuild in $1)
cd "$(dirname "$0")/.." && NODE_PATH="$1/node_modules" "$1/node_modules/.bin/esbuild" src/viewer3.js --bundle --minify --format=iife --legal-comments=inline --outfile=js/viewer3.js
