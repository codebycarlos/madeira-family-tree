cd "$(dirname "$0")"; for ((i=$1;i<$2;i+=2)); do bash get.sh $i $((i+1)) || exit 1; a=$(printf %04d $i); b=$(printf %04d $((i+1)))
magick $a.jpg -shave 50x60 \( $b.jpg -shave 50x60 \) +append -quality 85 p$a.jpg; echo p$a; done
