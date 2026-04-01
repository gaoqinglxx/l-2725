// 棋子类型
export type PieceType = 'king' | 'advisor' | 'elephant' | 'horse' | 'rook' | 'cannon' | 'pawn';

// 棋子颜色
export type PieceColor = 'red' | 'black';

// 棋子定义
export interface Piece {
  type: PieceType;
  color: PieceColor;
}

// 位置
export interface Position {
  row: number;
  col: number;
}

// 走棋记录
export interface Move {
  from: Position;
  to: Position;
  piece: Piece;
  captured?: Piece;
  notation: string;
}

// 游戏状态
export type GameStatus = 'playing' | 'red_wins' | 'black_wins' | 'draw';

// 游戏模式
export type GameMode = 'pvp' | 'pve';

// 游戏状态
export interface GameState {
  id: string;
  board: (Piece | null)[][];
  currentTurn: PieceColor;
  status: GameStatus;
  isCheck: boolean;
  checkedKing?: Position;
  moveHistory: Move[];
  mode: GameMode;
}

// API 响应
export interface ApiResponse<T> {
  success: boolean;
  data?: T;
  error?: string;
}

// 棋子中文名称映射
export const PIECE_NAMES: Record<PieceType, { red: string; black: string }> = {
  king: { red: '帅', black: '将' },
  advisor: { red: '仕', black: '士' },
  elephant: { red: '相', black: '象' },
  horse: { red: '馬', black: '马' },
  rook: { red: '車', black: '车' },
  cannon: { red: '炮', black: '砲' },
  pawn: { red: '兵', black: '卒' },
};

// 获取棋子显示名称
export function getPieceName(piece: Piece): string {
  return PIECE_NAMES[piece.type][piece.color];
}
