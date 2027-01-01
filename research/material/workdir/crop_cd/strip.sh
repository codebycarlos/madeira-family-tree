#!/bin/zsh
# strip.sh DIR BOOK OUT n n ...
d=$1; b=$2; o=$3; shift 3; a=()
for n in $@; do a+=( "(" $d/$b-$(printf %03d $n).jpg -crop 235x1330+35+60 +repage ")" ); done
magick $a +append $o
