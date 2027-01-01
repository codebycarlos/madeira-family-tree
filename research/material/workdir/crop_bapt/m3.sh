#!/bin/zsh
cd /private/tmp/claude-501/s/941281921152/scratchpad/ft/crop_bapt
b=$1; shift
while [ $# -gt 2 ]; do
L=(); for n in $1 $2 $3; do L+=( \( $(printf "%s-%04d.jpg" $b $n) -gravity center -crop 94%x97%+0+0 +repage -resize x1200 \) ); done
magick $L +append -colorspace Gray -level 12%,90% -gamma 0.8 -quality 88 p-$b-$1.jpg && echo p-$b-$1.jpg
shift 3; done
