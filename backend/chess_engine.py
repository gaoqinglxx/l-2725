"""
中国象棋规则引擎
实现完整的象棋规则验证和游戏逻辑
"""

from typing import Optional
from models import Piece, PieceType, PieceColor, Position, Move, GameStatus
import random


class ChessEngine:
    """中国象棋规则引擎"""

    def __init__(self):
        self.board: list[list[Optional[Piece]]] = self._create_initial_board()
        self.current_turn: PieceColor = PieceColor.RED
        self.move_history: list[Move] = []
        self.status: GameStatus = GameStatus.PLAYING
        self.is_check: bool = False
        self.checked_king_pos: Optional[Position] = None
        self.position_history: list[str] = [self._get_position_hash()]

    def _create_initial_board(self) -> list[list[Optional[Piece]]]:
        """创建初始棋盘布局"""
        board: list[list[Optional[Piece]]] = [[None for _ in range(9)] for _ in range(10)]

        # 黑方 (上方)
        board[0][0] = Piece(type=PieceType.ROOK, color=PieceColor.BLACK)
        board[0][1] = Piece(type=PieceType.HORSE, color=PieceColor.BLACK)
        board[0][2] = Piece(type=PieceType.ELEPHANT, color=PieceColor.BLACK)
        board[0][3] = Piece(type=PieceType.ADVISOR, color=PieceColor.BLACK)
        board[0][4] = Piece(type=PieceType.KING, color=PieceColor.BLACK)
        board[0][5] = Piece(type=PieceType.ADVISOR, color=PieceColor.BLACK)
        board[0][6] = Piece(type=PieceType.ELEPHANT, color=PieceColor.BLACK)
        board[0][7] = Piece(type=PieceType.HORSE, color=PieceColor.BLACK)
        board[0][8] = Piece(type=PieceType.ROOK, color=PieceColor.BLACK)
        board[2][1] = Piece(type=PieceType.CANNON, color=PieceColor.BLACK)
        board[2][7] = Piece(type=PieceType.CANNON, color=PieceColor.BLACK)
        for col in [0, 2, 4, 6, 8]:
            board[3][col] = Piece(type=PieceType.PAWN, color=PieceColor.BLACK)

        # 红方 (下方)
        board[9][0] = Piece(type=PieceType.ROOK, color=PieceColor.RED)
        board[9][1] = Piece(type=PieceType.HORSE, color=PieceColor.RED)
        board[9][2] = Piece(type=PieceType.ELEPHANT, color=PieceColor.RED)
        board[9][3] = Piece(type=PieceType.ADVISOR, color=PieceColor.RED)
        board[9][4] = Piece(type=PieceType.KING, color=PieceColor.RED)
        board[9][5] = Piece(type=PieceType.ADVISOR, color=PieceColor.RED)
        board[9][6] = Piece(type=PieceType.ELEPHANT, color=PieceColor.RED)
        board[9][7] = Piece(type=PieceType.HORSE, color=PieceColor.RED)
        board[9][8] = Piece(type=PieceType.ROOK, color=PieceColor.RED)
        board[7][1] = Piece(type=PieceType.CANNON, color=PieceColor.RED)
        board[7][7] = Piece(type=PieceType.CANNON, color=PieceColor.RED)
        for col in [0, 2, 4, 6, 8]:
            board[6][col] = Piece(type=PieceType.PAWN, color=PieceColor.RED)

        return board

    def reset(self):
        """重置游戏"""
        self.board = self._create_initial_board()
        self.current_turn = PieceColor.RED
        self.move_history = []
        self.status = GameStatus.PLAYING
        self.is_check = False
        self.checked_king_pos = None
        self.position_history = [self._get_position_hash()]

    def _get_position_hash(self) -> str:
        """生成当前局面哈希（包含棋盘和当前走棋方）"""
        rows: list[str] = []
        for row in self.board:
            row_cells: list[str] = []
            for piece in row:
                if piece is None:
                    row_cells.append(".")
                else:
                    row_cells.append(f"{piece.color.value[0]}{piece.type.value[0]}")
            rows.append(",".join(row_cells))
        return f"{self.current_turn.value}|{'/'.join(rows)}"

    def _in_bounds(self, row: int, col: int) -> bool:
        """检查位置是否在棋盘内"""
        return 0 <= row <= 9 and 0 <= col <= 8

    def _is_empty(self, row: int, col: int) -> bool:
        """检查位置是否为空"""
        return self._in_bounds(row, col) and self.board[row][col] is None

    def _is_enemy(self, row: int, col: int, color: PieceColor) -> bool:
        """检查位置是否有敌方棋子"""
        if not self._in_bounds(row, col):
            return False
        piece = self.board[row][col]
        return piece is not None and piece.color != color

    def _can_move_to(self, row: int, col: int, color: PieceColor) -> bool:
        """检查是否可以移动到该位置"""
        return self._is_empty(row, col) or self._is_enemy(row, col, color)

    def get_valid_moves(self, pos: Position) -> list[Position]:
        """获取指定位置棋子的所有有效走法"""
        piece = self.board[pos.row][pos.col]
        if piece is None:
            return []

        moves = self._get_potential_moves(pos, piece)
        
        # 过滤会导致己方被将军的走法
        valid_moves = []
        for move in moves:
            if self._is_safe_move(pos, move, piece.color):
                valid_moves.append(move)
        
        return valid_moves

    def _get_potential_moves(self, pos: Position, piece: Piece) -> list[Position]:
        """获取潜在走法（不考虑将军）"""
        moves: list[Position] = []
        row, col = pos.row, pos.col
        color = piece.color

        if piece.type == PieceType.ROOK:
            moves.extend(self._get_rook_moves(row, col, color))
        elif piece.type == PieceType.HORSE:
            moves.extend(self._get_horse_moves(row, col, color))
        elif piece.type == PieceType.ELEPHANT:
            moves.extend(self._get_elephant_moves(row, col, color))
        elif piece.type == PieceType.ADVISOR:
            moves.extend(self._get_advisor_moves(row, col, color))
        elif piece.type == PieceType.KING:
            moves.extend(self._get_king_moves(row, col, color))
        elif piece.type == PieceType.CANNON:
            moves.extend(self._get_cannon_moves(row, col, color))
        elif piece.type == PieceType.PAWN:
            moves.extend(self._get_pawn_moves(row, col, color))

        return moves

    def _get_rook_moves(self, row: int, col: int, color: PieceColor) -> list[Position]:
        """车的走法：直线任意格"""
        moves = []
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            for i in range(1, 10):
                nr, nc = row + dr * i, col + dc * i
                if not self._in_bounds(nr, nc):
                    break
                if self._is_empty(nr, nc):
                    moves.append(Position(row=nr, col=nc))
                elif self._is_enemy(nr, nc, color):
                    moves.append(Position(row=nr, col=nc))
                    break
                else:
                    break
        return moves

    def _get_horse_moves(self, row: int, col: int, color: PieceColor) -> list[Position]:
        """马的走法：日字，蹩马腿"""
        moves = []
        patterns = [
            (-2, -1, -1, 0), (-2, 1, -1, 0),
            (2, -1, 1, 0), (2, 1, 1, 0),
            (-1, -2, 0, -1), (-1, 2, 0, 1),
            (1, -2, 0, -1), (1, 2, 0, 1),
        ]
        for dr, dc, br, bc in patterns:
            nr, nc = row + dr, col + dc
            block_r, block_c = row + br, col + bc
            if self._can_move_to(nr, nc, color) and self._is_empty(block_r, block_c):
                moves.append(Position(row=nr, col=nc))
        return moves

    def _get_elephant_moves(self, row: int, col: int, color: PieceColor) -> list[Position]:
        """象/相的走法：田字对角，不能过河"""
        moves = []
        row_range = (5, 9) if color == PieceColor.RED else (0, 4)
        patterns = [(-2, -2, -1, -1), (-2, 2, -1, 1), (2, -2, 1, -1), (2, 2, 1, 1)]
        for dr, dc, br, bc in patterns:
            nr, nc = row + dr, col + dc
            block_r, block_c = row + br, col + bc
            if (self._can_move_to(nr, nc, color) and 
                self._is_empty(block_r, block_c) and 
                row_range[0] <= nr <= row_range[1]):
                moves.append(Position(row=nr, col=nc))
        return moves

    def _get_advisor_moves(self, row: int, col: int, color: PieceColor) -> list[Position]:
        """士/仕的走法：九宫内斜走一格"""
        moves = []
        row_range = (7, 9) if color == PieceColor.RED else (0, 2)
        col_range = (3, 5)
        for dr, dc in [(-1, -1), (-1, 1), (1, -1), (1, 1)]:
            nr, nc = row + dr, col + dc
            if (self._can_move_to(nr, nc, color) and
                row_range[0] <= nr <= row_range[1] and
                col_range[0] <= nc <= col_range[1]):
                moves.append(Position(row=nr, col=nc))
        return moves

    def _get_king_moves(self, row: int, col: int, color: PieceColor) -> list[Position]:
        """将/帅的走法：九宫内一步直行"""
        moves = []
        row_range = (7, 9) if color == PieceColor.RED else (0, 2)
        col_range = (3, 5)
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nr, nc = row + dr, col + dc
            if (self._can_move_to(nr, nc, color) and
                row_range[0] <= nr <= row_range[1] and
                col_range[0] <= nc <= col_range[1]):
                moves.append(Position(row=nr, col=nc))
        return moves

    def _get_cannon_moves(self, row: int, col: int, color: PieceColor) -> list[Position]:
        """炮的走法：直线移动，吃子需隔一子"""
        moves = []
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            jumped = False
            for i in range(1, 10):
                nr, nc = row + dr * i, col + dc * i
                if not self._in_bounds(nr, nc):
                    break
                if not jumped:
                    if self._is_empty(nr, nc):
                        moves.append(Position(row=nr, col=nc))
                    else:
                        jumped = True
                else:
                    if not self._is_empty(nr, nc):
                        if self._is_enemy(nr, nc, color):
                            moves.append(Position(row=nr, col=nc))
                        break
        return moves

    def _get_pawn_moves(self, row: int, col: int, color: PieceColor) -> list[Position]:
        """兵/卒的走法：过河前只能前进，过河后可横走"""
        moves = []
        forward = -1 if color == PieceColor.RED else 1
        crossed_river = row <= 4 if color == PieceColor.RED else row >= 5

        # 前进
        nr = row + forward
        if self._can_move_to(nr, col, color):
            moves.append(Position(row=nr, col=col))

        # 过河后可以横走
        if crossed_river:
            for dc in [-1, 1]:
                nc = col + dc
                if self._can_move_to(row, nc, color):
                    moves.append(Position(row=row, col=nc))

        return moves

    def _find_king(self, color: PieceColor) -> Optional[Position]:
        """找到指定颜色的将/帅位置"""
        for row in range(10):
            for col in range(9):
                piece = self.board[row][col]
                if piece and piece.type == PieceType.KING and piece.color == color:
                    return Position(row=row, col=col)
        return None

    def _is_in_check(self, color: PieceColor) -> bool:
        """检查指定颜色是否被将军"""
        king_pos = self._find_king(color)
        if not king_pos:
            return False

        enemy_color = PieceColor.BLACK if color == PieceColor.RED else PieceColor.RED

        # 检查是否有敌方棋子可以攻击到将/帅
        for row in range(10):
            for col in range(9):
                piece = self.board[row][col]
                if piece and piece.color == enemy_color:
                    potential_moves = self._get_potential_moves(Position(row=row, col=col), piece)
                    if king_pos in potential_moves:
                        return True

        # 检查将帅对面
        enemy_king_pos = self._find_king(enemy_color)
        if enemy_king_pos and king_pos.col == enemy_king_pos.col:
            min_row = min(king_pos.row, enemy_king_pos.row)
            max_row = max(king_pos.row, enemy_king_pos.row)
            blocked = False
            for r in range(min_row + 1, max_row):
                if self.board[r][king_pos.col]:
                    blocked = True
                    break
            if not blocked:
                return True

        return False

    def _is_safe_move(self, from_pos: Position, to_pos: Position, color: PieceColor) -> bool:
        """检查走法是否安全（不会导致己方被将军）"""
        # 临时执行走法
        original_piece = self.board[to_pos.row][to_pos.col]
        moving_piece = self.board[from_pos.row][from_pos.col]
        
        self.board[to_pos.row][to_pos.col] = moving_piece
        self.board[from_pos.row][from_pos.col] = None
        
        is_safe = not self._is_in_check(color)
        
        # 恢复棋盘
        self.board[from_pos.row][from_pos.col] = moving_piece
        self.board[to_pos.row][to_pos.col] = original_piece
        
        return is_safe

    def make_move(self, from_pos: Position, to_pos: Position) -> bool:
        """执行走棋"""
        piece = self.board[from_pos.row][from_pos.col]
        
        if not piece:
            return False
        
        if piece.color != self.current_turn:
            return False
        
        valid_moves = self.get_valid_moves(from_pos)
        if to_pos not in valid_moves:
            return False

        # 执行走棋
        captured = self.board[to_pos.row][to_pos.col]
        self.board[to_pos.row][to_pos.col] = piece
        self.board[from_pos.row][from_pos.col] = None

        # 记录走法
        notation = self._generate_notation(piece, from_pos, to_pos, captured)
        move = Move(
            from_pos=from_pos,
            to_pos=to_pos,
            piece=piece,
            captured=captured,
            notation=notation
        )
        self.move_history.append(move)

        # 检查胜负
        if captured and captured.type == PieceType.KING:
            self.status = GameStatus.RED_WINS if captured.color == PieceColor.BLACK else GameStatus.BLACK_WINS

        # 切换回合
        self.current_turn = PieceColor.BLACK if self.current_turn == PieceColor.RED else PieceColor.RED

        # 检查将军状态
        self.is_check = self._is_in_check(self.current_turn)
        if self.is_check:
            self.checked_king_pos = self._find_king(self.current_turn)
        else:
            self.checked_king_pos = None

        # 每次成功落子都记录一次局面，保证与 undo 一一对应
        position_hash = self._get_position_hash()
        self.position_history.append(position_hash)

        # 检查对方是否无子可走（将死或困毙都判负）
        if self._has_no_valid_moves(self.current_turn):
            self.status = GameStatus.RED_WINS if self.current_turn == PieceColor.BLACK else GameStatus.BLACK_WINS
            return True

        # 检查重复局面（三次重复判和）
        if self.position_history.count(position_hash) >= 3:
            self.status = GameStatus.DRAW

        return True

    def _has_no_valid_moves(self, color: PieceColor) -> bool:
        """检查指定方是否无任何合法走法"""
        for row in range(10):
            for col in range(9):
                piece = self.board[row][col]
                if piece and piece.color == color:
                    moves = self.get_valid_moves(Position(row=row, col=col))
                    if moves:
                        return False
        return True

    def _generate_notation(self, piece: Piece, from_pos: Position, to_pos: Position, captured: Optional[Piece]) -> str:
        """生成走法记号"""
        piece_names = {
            PieceType.KING: ("帅", "将"),
            PieceType.ADVISOR: ("仕", "士"),
            PieceType.ELEPHANT: ("相", "象"),
            PieceType.HORSE: ("馬", "马"),
            PieceType.ROOK: ("車", "车"),
            PieceType.CANNON: ("炮", "砲"),
            PieceType.PAWN: ("兵", "卒"),
        }
        name = piece_names[piece.type][0 if piece.color == PieceColor.RED else 1]
        capture_str = "吃" if captured else ""
        return f"{name}{from_pos.col + 1}{capture_str}→{to_pos.col + 1}"

    def undo_move(self) -> bool:
        """悔棋"""
        if not self.move_history:
            return False

        last_move = self.move_history.pop()
        
        # 恢复棋盘状态
        self.board[last_move.from_pos.row][last_move.from_pos.col] = last_move.piece
        self.board[last_move.to_pos.row][last_move.to_pos.col] = last_move.captured
        
        # 恢复回合
        self.current_turn = PieceColor.BLACK if self.current_turn == PieceColor.RED else PieceColor.RED
        if len(self.position_history) > 1:
            self.position_history.pop()
        
        # 重置状态
        self.status = GameStatus.PLAYING
        self.is_check = self._is_in_check(self.current_turn)
        if self.is_check:
            self.checked_king_pos = self._find_king(self.current_turn)
        else:
            self.checked_king_pos = None

        return True

    def get_ai_move(self) -> Optional[tuple[Position, Position]]:
        """简单 AI：随机选择一个有效走法"""
        all_moves: list[tuple[Position, Position]] = []
        
        for row in range(10):
            for col in range(9):
                piece = self.board[row][col]
                if piece and piece.color == self.current_turn:
                    from_pos = Position(row=row, col=col)
                    valid_moves = self.get_valid_moves(from_pos)
                    for to_pos in valid_moves:
                        all_moves.append((from_pos, to_pos))

        if not all_moves:
            return None

        # 优先吃子
        capture_moves = []
        for from_pos, to_pos in all_moves:
            if self.board[to_pos.row][to_pos.col]:
                capture_moves.append((from_pos, to_pos))
        
        if capture_moves:
            return random.choice(capture_moves)
        
        return random.choice(all_moves)
