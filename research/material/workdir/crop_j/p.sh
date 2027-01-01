# pair death scans $1..$2 (even start) once $2+1 exists
cd /private/tmp/claude-501/s/941281921152/scratchpad/ft
for i in $(seq $1 2 $2); do a=$(printf %04d $i); b=$(printf %04d $((i+1))); [ -s img/b5094-$b.jpg ] && magick img/b5094-$a.jpg img/b5094-$b.jpg +append crop_j/d$a.jpg; done; ls crop_j | grep ^d | tail -1; date
