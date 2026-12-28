(cd /tmp/t/fb && exec timeout 500 node rtdb.js >/tmp/t/rtdb.log 2>&1) & P=$!
timeout 500 python3 /tmp/h/srv.py >/tmp/h/srv.log 2>&1 & S=$!
sleep 4; timeout 460 python3 /tmp/h/tt2.py "$@"; kill $P $S
