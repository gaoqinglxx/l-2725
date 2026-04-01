"""
Smoke Test - 中国象棋 API
"""

import requests
import sys

BASE_URL = "http://localhost:38082"

def test_health():
    """测试健康检查接口"""
    response = requests.get(f"{BASE_URL}/api/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    print("[PASS] Health Check")

def test_create_game():
    """测试创建游戏"""
    response = requests.post(
        f"{BASE_URL}/api/game/new",
        json={"mode": "pvp"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["currentTurn"] == "red"
    assert data["status"] == "playing"
    assert len(data["board"]) == 10
    print("[PASS] Create Game")
    return data["id"]

def test_get_valid_moves(game_id: str):
    """测试获取有效走法"""
    # 测试红方兵的走法
    response = requests.get(
        f"{BASE_URL}/api/game/{game_id}/valid-moves?row=6&col=0"
    )
    assert response.status_code == 200
    moves = response.json()
    assert len(moves) == 1  # 兵只能前进一步
    assert moves[0]["row"] == 5
    print("[PASS] Get Valid Moves")

def test_make_move(game_id: str):
    """测试走棋"""
    response = requests.post(
        f"{BASE_URL}/api/game/{game_id}/move",
        json={
            "from": {"row": 6, "col": 0},
            "to": {"row": 5, "col": 0}
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["currentTurn"] == "black"
    assert len(data["moveHistory"]) == 1
    print("[PASS] Make Move")

def test_undo_move(game_id: str):
    """测试悔棋"""
    response = requests.post(f"{BASE_URL}/api/game/{game_id}/undo")
    assert response.status_code == 200
    data = response.json()
    assert data["currentTurn"] == "red"
    assert len(data["moveHistory"]) == 0
    print("[PASS] Undo Move")

def test_ai_game():
    """测试人机对战"""
    # 创建人机游戏
    response = requests.post(
        f"{BASE_URL}/api/game/new",
        json={"mode": "pve"}
    )
    assert response.status_code == 200
    game_id = response.json()["id"]
    
    # 红方走棋
    response = requests.post(
        f"{BASE_URL}/api/game/{game_id}/move",
        json={
            "from": {"row": 6, "col": 0},
            "to": {"row": 5, "col": 0}
        }
    )
    assert response.status_code == 200
    
    # AI 走棋
    response = requests.post(f"{BASE_URL}/api/game/{game_id}/ai-move")
    assert response.status_code == 200
    data = response.json()
    assert data["currentTurn"] == "red"
    assert len(data["moveHistory"]) == 2
    print("[PASS] AI Game")

def main():
    print("=" * 50)
    print("中国象棋 API Smoke Test")
    print("=" * 50)
    
    try:
        test_health()
        game_id = test_create_game()
        test_get_valid_moves(game_id)
        test_make_move(game_id)
        test_undo_move(game_id)
        test_ai_game()
        
        print("=" * 50)
        print("All tests passed! ✓")
        print("=" * 50)
        return 0
    except AssertionError as e:
        print(f"[FAIL] {e}")
        return 1
    except requests.exceptions.ConnectionError:
        print("[FAIL] Cannot connect to API server")
        return 1

if __name__ == "__main__":
    sys.exit(main())
