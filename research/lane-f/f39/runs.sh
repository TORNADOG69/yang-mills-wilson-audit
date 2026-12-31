sd=$1; shift; o=os/${sd}_$(echo "$*"|tr ' ' _); [ -s $o ] || { SD=$sd ./sdual $* | sed "s/^/SD $sd /" > $o.t && mv $o.t $o; }
