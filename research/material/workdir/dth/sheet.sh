#!/bin/bash
# sheet.sh BOOK : contact sheets of the margin column (both page halves have the margin on the left)
cd "$(dirname "$0")"
mkdir -p m; rm -f m/$1-*
for f in $1-0*.jpg; do magick "$f" -crop 36%x100%+0+0 +repage -resize 420x -gravity north -background white -splice 0x26 -pointsize 20 -annotate +0+2 "${f%.jpg}" m/$f; done
magick montage m/$1-*.jpg -tile 5x2 -geometry +3+3 m/S$1-%d.jpg
ls m/S$1-*
