#!/bin/sh
set -eu
[ $# -ge 2 ] || { echo "usage: htr.sh out-dir image..." >&2; exit 1; }
home=${HTR_HOME:-$(cd "$(dirname "$0")/../.." && pwd)/familia-vieira-htr}
out=$1
shift
mkdir -p "$out"
for image in "$@"; do
  name=$(basename "${image%.*}")
  copy="$out/$name.input.${image##*.}"
  cp "$image" "$copy"
  "$home/venv/bin/kraken" -i "$copy" "$out/$name.txt" segment -bl ocr -m "$home/model/traprinq.mlmodel"
  rm "$copy"
done
