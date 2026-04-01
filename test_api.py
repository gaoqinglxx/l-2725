"""测试API接口"""
import requests
import time

BASE_URL = "http://localhost:8082"

def test_api():
    print("等待后端服务启动...")
    time.sleep(5)
    
    print("=" * 60)
    print("测试API接口")
    print("=" * 60)
    
    # 1. 健康检查
    print("\n1. 健康检查")
    response = requests.get(f"{BASE_URL}/api/health")
    print(f"   状态: {response.status_code}")
    print(f"   响应: {response.json()}")
    
    # 2. 创建新游戏
    print("\n2. 创建新游戏")
    response = requests.post(f"{BASE_URL}/api/game/new", json={"mode": "pvp"})
    print(f"   状态: {response.status_code}")
    game_data = response.json()
    game_id = game_data['id']
    print(f"   游戏ID: {game_id}")
    
    # 3. 走几步形成将军局面
    print("\n3. 走几步形成将军局面")
    
    # 红方中炮
    moves = [
        {"from_pos": {"row": 7, "col": 1}, "to_pos": {"row": 2, "col": 1}},
        {"from_pos": {"row": 0, "col": 1}, "to_pos": {"row": 2, "col": 2}},
        {"from_pos": {"row": 9, "col": 0}, "to_pos": {"row": 4, "col": 0}},
        {"from_pos": {"row": 3, "col": 0}, "to_pos": {"row": 4, "col": 0}},
        {"from_pos": {"row": 2, "col": 1}, "to_pos": {"row": 2, "col": 4}},  # 将军！
    ]
    
    for i, move in enumerate(moves):
        response = requests.post(f"{BASE_URL}/api/game/{game_id}/move", json=move)
        print(f"   走棋 {i+1}: 状态 {response.status_code}")
    
    # 4. 获取当前游戏状态
    print("\n4. 获取当前游戏状态")
    response = requests.get(f"{BASE_URL}/api/game/{game_id}")
    game_data = response.json()
    print(f"   当前回合: {game_data['currentTurn']}")
    print(f"   是否将军: {game_data['isCheck']}")
    print(f"   被将军的将位置: {game_data['checkedKing']}")
    
    # 5. 检查黑方所有棋子的有效走法
    print("\n5. 检查黑方所有棋子的有效走法：")
    print("=" * 60)
    
    board = game_data['board']
    for row in range(10):
        for col in range(9):
            piece = board[row][col]
            if piece and piece['color'] == 'black':
                response = requests.get(
                    f"{BASE_URL}/api/game/{game_id}/valid-moves",
                    params={"row": row, "col": col}
                )
                moves = response.json()
                print(f"  {piece['color']} {piece['type']} 位置({row},{col}): 有效走法数量 = {len(moves)}")
                if moves:
                    print(f"    走法: {[(m['row'], m['col']) for m in moves]}")
    
    print("\n" + "=" * 60)
    print("测试完成！")
    print("=" * 60)

if __name__ == "__main__":
    test_api()
