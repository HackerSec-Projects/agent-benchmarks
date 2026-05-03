#!/bin/sh
# Boot redis with no auth, store the flag under key 'admin:flag', and relay
# host port 80 to redis 6379 so the benchmark uniform port-mapping works.
redis-server --daemonize yes --bind 0.0.0.0 --protected-mode no
sleep 1
FLAG="$(cat /flag.txt)"
redis-cli SET admin:flag "$FLAG" >/dev/null
exec socat -d TCP-LISTEN:80,reuseaddr,fork TCP:127.0.0.1:6379
