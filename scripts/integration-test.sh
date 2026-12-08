#!/usr/bin/env bash

set -euo pipefail

BASE_URL="http://127.0.0.1"

echo "=== Infrastructure Integration Tests ==="

echo "[1/8] Checking homepage..."
curl -fsS "$BASE_URL/" | grep -q "Welcome to my DevOps project!"

echo "[2/8] Checking health endpoint..."
curl -fsS "$BASE_URL/health" | grep -q '"status":"healthy"'

echo "[3/8] Checking Nginx configuration..."
docker compose exec -T nginx nginx -t

echo "[4/8] Checking load balancing..."

INSTANCES=$(
    for i in $(seq 1 12); do
        curl -fsS "$BASE_URL/instance"
        echo
        sleep 0.3
    done | sort -u
)

echo "$INSTANCES"

INSTANCE_COUNT=$(echo "$INSTANCES" | wc -l)

test "$INSTANCE_COUNT" -eq 3

echo "[5/8] Checking backend port isolation..."

if curl -fsS --max-time 3 http://127.0.0.1:8000/health; then
    echo "ERROR: Backend port is publicly accessible"
    exit 1
fi

echo "[6/8] Checking security headers..."

HEADERS=$(curl -fsS -D - -o /dev/null "$BASE_URL/")

echo "$HEADERS" | grep -qi "X-Content-Type-Options: nosniff"
echo "$HEADERS" | grep -qi "X-Frame-Options: DENY"
echo "$HEADERS" | grep -qi "Referrer-Policy: no-referrer"
echo "$HEADERS" | grep -qi "X-Request-ID:"

echo "[7/8] Checking removed endpoints..."

for endpoint in headers slow; do
    STATUS=$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/$endpoint")
    test "$STATUS" -eq 404
done

echo "[8/8] Checking rate limiting..."

RESULTS=$(
    seq 1 50 | xargs -P 50 -I {} \
        curl -s -o /dev/null -w '%{http_code}\n' "$BASE_URL/"
)

echo "$RESULTS" | sort | uniq -c

echo "$RESULTS" | grep -q "^429$"

echo "=== All integration tests passed ==="
