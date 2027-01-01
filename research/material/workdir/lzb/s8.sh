#!/bin/zsh
# s8.sh from to : sheets of 8 pages from book 42493
a=(); for i in {$1..$2}; do n=$(printf %03d $i); a+=(lzb/42493-$n.jpg lzb/42493-${n}v.jpg); done
for ((k=1;k<=$#a;k+=8)); do e=$((k+7)); ((e>$#a)) && e=$#a; magick montage $a[$k,$e] -gravity center -crop 92%x92%+0+0 +repage -tile 4x2 -geometry 500x+3+3 lzb/t-$(basename $a[$k] .jpg).jpg; echo lzb/t-$(basename $a[$k]); done
