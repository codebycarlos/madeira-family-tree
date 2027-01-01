#!/bin/zsh
cd /private/tmp/claude-501/s/941281921152/scratchpad/ft/crop_bapt
b=$1; shift
while [ $# -gt 1 ]; do
a=$(printf "%s-%04d.jpg" $b $1); c=$(printf "%s-%04d.jpg" $b $2)
magick \( $a -gravity center -crop 92%x97%+0+0 +repage -resize x1400 \) \( $c -gravity center -crop 92%x97%+0+0 +repage -resize x1400 \) +append -colorspace Gray -level 12%,88% -gamma 0.8 -quality 88 p-$b-$1.jpg; echo p-$b-$1.jpg
shift 2; done
