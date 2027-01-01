q(){ echo "## $*"; ./q.py "$@" | grep -v '^$' | sed 's/Registo de casamento/C/;s/Registo de batismo/B/' | cut -c1-210 | head -${N:-30}; }
