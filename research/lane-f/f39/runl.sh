o=ol/$(echo "$*"|tr ' ' _); [ -s $o ] || { ./local $* > $o.t && mv $o.t $o; }
