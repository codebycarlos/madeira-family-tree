#!/bin/sh
# Enlarge one area of a scan to read old handwriting: enhance.sh in.jpg WxH+X+Y out.png
magick "$1" -crop "$2" +repage -filter Lanczos -resize 300% -colorspace Gray -normalize "$3"
