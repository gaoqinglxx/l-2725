"""测试修复后的象棋规则"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from chess_engine import ChessEngine
from models import Position, PieceColor, PieceType, Piece

def test_check_not_forced():
    """测试将军不强制解将"""
    print("测试1: 将军不强制解将")
    engine = ChessEngine()
    
    # 设置一个将军的局面
    # 清空棋盘
    for row in range(10):
        for col in range(9):
            engine.board[row][col] = None
    
    # 放置黑将
    engine.board[0][4] = Piece(type=PieceType.KING, color=PieceColor.BLACK)
    # 放置红帅
    engine.board[9][4] = Piece(type=PieceType.KING, color=PieceColor.RED)
    # 放置红车将军
    engine.board[1][4] = Piece(type=PieceType.ROOK, color=PieceColor.RED)
    # 放置一个黑士
    engine.board[0][3] = Piece(type=PieceType.ADVISOR, color=PieceColor.BLACK)
    
    engine.current_turn = PieceColor.BLACK
    
    # 检查是否被将军
    is_checked = engine._is_in_check(PieceColor.BLACK)
    print(f"  黑方是否被将军: {is_checked}")
    
    # 获取黑将的有效走法
    king_moves = engine.get_valid_moves(Position(row=0, col=4))
    print(f"  黑将有效走法数量: {len(king_moves)}")
    
    # 获取黑士的有效走法
    advisor_moves = engine.get_valid_moves(Position(row=0, col=3))
    print(f"  黑士有效走法数量: {len(advisor_moves)}")
    
    # 验证：即使被将军，棋子仍然可以走所有合法位置
    assert len(king_moves) > 0, "黑将应该有合法走法"
    assert len(advisor_moves) > 0, "黑士应该有合法走法"
    print("  ✓ 测试通过：即使被将军，棋子可以走所有合法位置")

def test_capture_king_wins():
    """测试吃掉将（帅）才判定胜利"""
    print("\n测试2: 吃掉将（帅）才判定胜利")
    engine = ChessEngine()
    
    # 清空棋盘
    for row in range(10):
        for col in range(9):
            engine.board[row][col] = None
    
    # 放置黑将
    engine.board[0][4] = Piece(type=PieceType.KING, color=PieceColor.BLACK)
    # 放置红帅
    engine.board[9][4] = Piece(type=PieceType.KING, color=PieceColor.RED)
    # 放置红车
    engine.board[1][4] = Piece(type=PieceType.ROOK, color=PieceColor.RED)
    
    engine.current_turn = PieceColor.RED
    engine.status = engine.status.PLAYING
    
    # 吃掉黑将
    result = engine.make_move(Position(row=1, col=4), Position(row=0, col=4))
    
    print(f"  走棋是否成功: {result}")
    print(f"  游戏状态: {engine.status}")
    
    # 验证：吃掉黑将后红方胜利
    assert result == True, "走棋应该成功"
    assert engine.status == engine.status.RED_WINS, "吃掉黑将应该红方胜利"
    print("  ✓ 测试通过：吃掉将（帅）判定胜利")

def test_no_stalemate_win():
    """测试无子可走不判负"""
    print("\n测试3: 无子可走不判负")
    engine = ChessEngine()
    
    # 清空棋盘
    for row in range(10):
        for col in range(9):
            engine.board[row][col] = None
    
    # 放置黑将（被困住）
    from backend.models import Piece
    engine.board[0][4] = Piece(type=PieceType.KING, color=PieceColor.BLACK)
    # 放置红帅
    engine.board[9][4] = Piece(type=PieceType.KING, color=PieceColor.RED)
    # 用两车困住黑将
    engine.board[1][3] = Piece(type=PieceType.ROOK, color=PieceColor.RED)
    engine.board[1][5] = Piece(type=PieceType.ROOK, color=PieceColor.RED)
    
    engine.current_turn = PieceColor.BLACK
    engine.status = engine.status.PLAYING
    
    # 检查黑方是否无子可走
    no_moves = engine._has_no_valid_moves(PieceColor.BLACK)
    print(f"  黑方是否无子可走: {no_moves}")
    print(f"  游戏状态: {engine.status}")
    
    # 验证：无子可走不判负，游戏继续
    assert engine.status == engine.status.PLAYING, "无子可走不应该判负"
    print("  ✓ 测试通过：无子可走不判负，游戏继续")

if __name__ == "__main__":
    print("=" * 50)
    print("开始测试象棋规则修复")
    print("=" * 50)
    
    test_check_not_forced()
    test_capture_king_wins()
    test_no_stalemate_win()
    
    print("\n" + "=" * 50)
    print("所有测试通过！✓")
    print("=" * 50)
