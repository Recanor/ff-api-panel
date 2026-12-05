#!/usr/bin/env bash
# curl examples for FF API PANEL. Usage: FF_API_KEY=your_key ./examples.sh
# Based on the public docs at https://ff-api.com — verify field names there.
set -euo pipefail
: "${FF_API_KEY:?Set FF_API_KEY first}"
BASE="https://ff-api.com"
H=(--header "X-API-Key: $FF_API_KEY" --header 'Content-Type: application/json')

echo "# Health"
curl -s "$BASE/health"; echo

echo "# Free Fire lookup"
curl -s -X POST "$BASE/api/freefire/get" "${H[@]}" --data '{"uid":"1234567"}'; echo

echo "# Free Fire profile + outfit image"
curl -s -X POST "$BASE/api/freefire/profile" "${H[@]}" --data '{"uid":"1234567"}'; echo

# Uncomment to redeem (spends a real code!)
# curl -s -X POST "$BASE/api/freefire/redeem" "${H[@]}" \
#   --data '{"uid":"1234567","code":"YOUR16CHARCARDPIN"}'
#
# curl -s -X POST "$BASE/api/freefire/redeem/status" "${H[@]}" \
#   --data '{"request_id":"YOUR_REQUEST_ID"}'
#
# PUBG (18-char code, 64-hex client_request_id):
# curl -s -X POST "$BASE/api/pubg/redeem" "${H[@]}" \
#   --data "{\"uid\":\"51434389648\",\"code\":\"YOUR18CHARCODEHERE\",\"client_request_id\":\"$(openssl rand -hex 32)\"}"
