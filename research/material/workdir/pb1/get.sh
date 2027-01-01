cd "$(dirname "$0")"; for n in "$@"; do n=$(printf %04d $((10#$n))); u=$(grep "^$n.jpg" urls.txt | head -1 | cut -d' ' -f2); [ -s $n.jpg ] || ../fetch.py "$u" $n.jpg || exit 1; done
