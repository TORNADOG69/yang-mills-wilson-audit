o=out/$(echo "$*"|tr ' ' _); [ -s $o ] || { ./flux $* > $o.t && mv $o.t $o; }
