#!/bin/zsh
# strip.sh BOOK out n n n... : margins side by side
b=$1; o=$2; shift 2; a=()
for n in $@; do a+=( "(" $b-$(printf %03d $n).jpg -crop 420x1330+45+60 +repage ")" ); done
magick $a +append -resize 70% $o
