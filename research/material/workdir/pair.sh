b=$1; s=$2; e=$3; i=$s
while [ $i -le $e ]; do a=$(printf %04d $i); c=$(printf %04d $((i+1))); f="img/b$b-$c.jpg"; [ -s "$f" ] || f=""
magick img/b$b-$a.jpg $f +append crop_v/am$b-$a.jpg; i=$((i+2)); done
