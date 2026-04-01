#!/bin/bash
# Smoke Test - 中国象棋 API

set -e

BASE_URL="http://localhost:38082"
FRONTEND_URL="http://localhost:38081"

echo "=================================================="
echo "中国象棋 API Smoke Test"
echo "=================================================="

# Test 1: Health Check
echo -n "[TEST] Health Check... "
HEALTH=$(curl -s "${BASE_URL}/api/health")
if echo "$HEALTH" | grep -q '"status":"healthy"'; then
    echo "[PASS]"
else
    echo "[FAIL]"
    exit 1
fi

# Test 2: Create Game
echo -n "[TEST] Create Game... "
GAME=$(curl -s -X POST "${BASE_URL}/api/game/new" -H "Content-Type: application/json" -d '{"mode":"pvp"}')
GAME_ID=$(echo "$GAME" | grep -o '"id":"[^"]*"' | cut -d'"' -f4)
if [ -n "$GAME_ID" ] && echo "$GAME" | grep -q '"currentTurn":"red"'; then
    echo "[PASS] (Game ID: $GAME_ID)"
else
    echo "[FAIL]"
    exit 1
fi

# Test 3: Get Valid Moves
echo -n "[TEST] Get Valid Moves... "
MOVES=$(curl -s "${BASE_URL}/api/game/${GAME_ID}/valid-moves?row=6&col=0")
if echo "$MOVES" | grep -q '"row":5'; then
    echo "[PASS]"
else
    echo "[FAIL]"
    exit 1
fi

# Test 4: Make Move
echo -n "[TEST] Make Move... "
MOVE_RESULT=$(curl -s -X POST "${BASE_URL}/api/game/${GAME_ID}/move" \
    -H "Content-Type: application/json" \
    -d '{"from":{"row":6,"col":0},"to":{"row":5,"col":0}}')
if echo "$MOVE_RESULT" | grep -q '"currentTurn":"black"'; then
    echo "[PASS]"
else
    echo "[FAIL]"
    exit 1
fi

# Test 5: Undo Move
echo -n "[TEST] Undo Move... "
UNDO_RESULT=$(curl -s -X POST "${BASE_URL}/api/game/${GAME_ID}/undo")
if echo "$UNDO_RESULT" | grep -q '"currentTurn":"red"'; then
    echo "[PASS]"
else
    echo "[FAIL]"
    exit 1
fi

# Test 6: Frontend
echo -n "[TEST] Frontend Service... "
FRONTEND=$(curl -s "${FRONTEND_URL}/" | head -1)
if echo "$FRONTEND" | grep -q 'DOCTYPE'; then
    echo "[PASS]"
else
    echo "[FAIL]"
    exit 1
fi

# Test 7: API Proxy (via Frontend)
echo -n "[TEST] API Proxy... "
PROXY_HEALTH=$(curl -s "${FRONTEND_URL}/api/health")
if echo "$PROXY_HEALTH" | grep -q '"status":"healthy"'; then
    echo "[PASS]"
else
    echo "[FAIL]"
    exit 1
fi

echo "=================================================="
echo "All tests passed! ✓"
echo "=================================================="
