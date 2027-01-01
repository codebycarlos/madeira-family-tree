#!/bin/zsh
# sheet.sh out files... : 6 pages a sheet, borders trimmed
o=$1; shift
magick montage "$@" -gravity center -crop 90%x92%+0+0 +repage -tile 3x2 -geometry 660x+4+4 $o; echo $o
