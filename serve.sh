#!/bin/sh
# Builds the prototype and serves it locally.
#   ./serve.sh          -> http://localhost:8765
#   ./serve.sh 9000     -> another port
cd "$(dirname "$0")" || exit 1
PORT="${1:-8765}"
python3 prototype/build_site.py || exit 1
echo ""
echo "  Kitchen screen:   http://localhost:$PORT/"
echo "  Phone app:        http://localhost:$PORT/phone.html"
echo "  Character maker:  http://localhost:$PORT/maker/"
echo "  Stop with Ctrl+C"
echo ""
( sleep 1; open "http://localhost:$PORT/" 2>/dev/null || xdg-open "http://localhost:$PORT/" 2>/dev/null ) &
exec python3 -m http.server "$PORT" --directory docs
