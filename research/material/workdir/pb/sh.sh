# sh.sh A : contact sheet of folios A and A+1
a=$1; b=$(printf %03d $((10#$a+1)))
magick $a.jpg ${a}v.jpg $b.jpg ${b}v.jpg -resize 740x1068! +append t$a.jpg
