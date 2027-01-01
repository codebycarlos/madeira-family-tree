magick "$1" -crop "$2" +repage -colorspace Gray -resize 250% -normalize -level ${4:-10%,85%} "$3"
