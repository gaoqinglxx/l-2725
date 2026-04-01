"""调试将军时黑方棋子不能移动的问题"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from chess_engine import ChessEngine
from models import Position, PieceColor, PieceType, Piece

def debug_check_scenario():
    """调试将军场景"""
    print("=" * 60)
    print("调试将军时黑方棋子移动问题")
    print("=" * 60)
    
    engine = ChessEngine()
    
    # 先重置到初始局面
    engine.reset()
    
    # 走几步形成将军局面
    # 1. 红方中炮
    print("\n1. 红方走中炮")
    engine.make_move(Position(row=7, col=1), Position(row=2, col=1))
    print(f"   当前回合: {engine.current_turn}")
    print(f"   是否将军: {engine.is_check}")
    
    # 2. 黑方跳马
    print("\n2. 黑方跳马")
    engine.make_move(Position(row=0, col=1), Position(row=2, col=2))
    print(f"   当前回合: {engine.current_turn}")
    print(f"   是否将军: {engine.is_check}")
    
    # 3. 红方进车准备将军
    print("\n3. 红方进车")
    engine.make_move(Position(row=9, col=0), Position(row=4, col=0))
    print(f"   当前回合: {engine.current_turn}")
    print(f"   是否将军: {engine.is_check}")
    
    # 4. 黑方挺卒
    print("\n4. 黑方挺卒")
    engine.make_move(Position(row=3, col=0), Position(row=4, col=0))
    print(f"   当前回合: {engine.current_turn}")
    print(f"   是否将军: {engine.is_check}")
    
    # 5. 红方将军
    print("\n5. 红方将军！")
    engine.make_move(Position(row=2, col=1), Position(row=2, col=4))
    print(f"   当前回合: {engine.current_turn}")
    print(f"   是否将军: {engine.is_check}")
    print(f"   被将军的将位置: {engine.checked_king_pos}")
    
    # 现在检查黑方所有棋子的有效走法
    print("\n" + "=" * 60)
    print("检查黑方所有棋子的有效走法：")
    print("=" * 60)
    
    black_pieces = []
    for row in range(10):
        for col in range(9):
            piece = engine.board[row][col]
            if piece and piece.color == PieceColor.BLACK:
                black_pieces.append((row, col, piece))
    
    for row, col, piece in black_pieces:
        moves = engine.get_valid_moves(Position(row=row, col=col))
        piece_name = f"{piece.color.value} {piece.type.value}"
        print(f"  {piece_name} 位置({row},{col}): 有效走法数量 = {len(moves)}")
        if moves:
            print(f"    走法: {[(m.row, m.col) for m in moves]}")
    
    print("\n" + "=" * 60)
    print("特别检查黑方车和马：")
    print("=" * 60)
    
    # 专门检查黑车
    rook_pos = Position(row=0, col=0)
    if engine.board[0][0] and engine.board[0][0].type == PieceType.ROOK:
        rook_moves = engine.get_valid_moves(rook_pos)
        print(f"  黑车(0,0) 潜在走法: {len(engine._get_potential_moves(rook_pos, engine.board[0][0]))}")
        print(f"  黑车(0,0) 有效走法: {len(rook_moves)}")
        print(f"  走法: {[(m.row, m.col) for m in rook_moves]}")
    
    # 专门检查黑马
    horse_pos = Position(row=0, col=7)
    if engine.board[0][7] and engine.board[0][7].type == PieceType.HORSE:
        horse_moves = engine.get_valid_moves(horse_pos)
        print(f"  黑马(0,7) 潜在走法: {len(engine._get_potential_moves(horse_pos, engine.board[0][7]))}")
        print(f"  黑马(0,7) 有效走法: {len(horse_moves)}")
        print(f"  走法: {[(m.row, m.col) for m in horse_moves]}")

if __name__ == "__main__":
    debug_check_scenario()
