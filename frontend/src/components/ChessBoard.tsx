import { useMemo } from 'react';
import type { Piece, Position } from '@/types/chess';
import { ChessPiece } from './ChessPiece';

interface ChessBoardProps {
  board: (Piece | null)[][];
  selectedPosition: Position | null;
  validMoves: Position[];
  checkedKingPosition: Position | null;
  onCellClick: (row: number, col: number) => void;
}

const CELL_SIZE = 60;
const BOARD_PADDING = 30;

export function ChessBoard({
  board,
  selectedPosition,
  validMoves,
  checkedKingPosition,
  onCellClick,
}: ChessBoardProps) {
  const validMoveSet = useMemo(() => {
    return new Set(validMoves.map((pos) => `${pos.row}-${pos.col}`));
  }, [validMoves]);

  const isValidMove = (row: number, col: number) => {
    return validMoveSet.has(`${row}-${col}`);
  };

  const isSelected = (row: number, col: number) => {
    return selectedPosition?.row === row && selectedPosition?.col === col;
  };

  const isCheckedKing = (row: number, col: number) => {
    return checkedKingPosition?.row === row && checkedKingPosition?.col === col;
  };

  return (
    <div className="relative board-texture rounded-xl shadow-2xl" style={{
      width: CELL_SIZE * 8 + BOARD_PADDING * 2,
      height: CELL_SIZE * 9 + BOARD_PADDING * 2,
      padding: BOARD_PADDING,
    }}>
      {/* 棋盘线条 SVG */}
      <svg
        className="absolute inset-0 pointer-events-none"
        width="100%"
        height="100%"
        style={{ padding: BOARD_PADDING }}
      >
        {/* 横线 */}
        {Array.from({ length: 10 }).map((_, i) => (
          <line
            key={`h-${i}`}
            x1="0"
            y1={i * CELL_SIZE}
            x2={8 * CELL_SIZE}
            y2={i * CELL_SIZE}
            stroke="var(--board-line)"
            strokeWidth="1.5"
          />
        ))}
        {/* 竖线 - 上半部分 */}
        {Array.from({ length: 9 }).map((_, i) => (
          <line
            key={`v-top-${i}`}
            x1={i * CELL_SIZE}
            y1="0"
            x2={i * CELL_SIZE}
            y2={4 * CELL_SIZE}
            stroke="var(--board-line)"
            strokeWidth="1.5"
          />
        ))}
        {/* 竖线 - 下半部分 */}
        {Array.from({ length: 9 }).map((_, i) => (
          <line
            key={`v-bottom-${i}`}
            x1={i * CELL_SIZE}
            y1={5 * CELL_SIZE}
            x2={i * CELL_SIZE}
            y2={9 * CELL_SIZE}
            stroke="var(--board-line)"
            strokeWidth="1.5"
          />
        ))}
        {/* 边框竖线 */}
        <line
          x1="0"
          y1={4 * CELL_SIZE}
          x2="0"
          y2={5 * CELL_SIZE}
          stroke="var(--board-line)"
          strokeWidth="1.5"
        />
        <line
          x1={8 * CELL_SIZE}
          y1={4 * CELL_SIZE}
          x2={8 * CELL_SIZE}
          y2={5 * CELL_SIZE}
          stroke="var(--board-line)"
          strokeWidth="1.5"
        />
        {/* 九宫格斜线 - 上方 */}
        <line
          x1={3 * CELL_SIZE}
          y1="0"
          x2={5 * CELL_SIZE}
          y2={2 * CELL_SIZE}
          stroke="var(--board-line)"
          strokeWidth="1.5"
        />
        <line
          x1={5 * CELL_SIZE}
          y1="0"
          x2={3 * CELL_SIZE}
          y2={2 * CELL_SIZE}
          stroke="var(--board-line)"
          strokeWidth="1.5"
        />
        {/* 九宫格斜线 - 下方 */}
        <line
          x1={3 * CELL_SIZE}
          y1={7 * CELL_SIZE}
          x2={5 * CELL_SIZE}
          y2={9 * CELL_SIZE}
          stroke="var(--board-line)"
          strokeWidth="1.5"
        />
        <line
          x1={5 * CELL_SIZE}
          y1={7 * CELL_SIZE}
          x2={3 * CELL_SIZE}
          y2={9 * CELL_SIZE}
          stroke="var(--board-line)"
          strokeWidth="1.5"
        />
        {/* 楚河汉界 */}
        <text
          x={CELL_SIZE * 1.5}
          y={CELL_SIZE * 4.6}
          fill="var(--board-line)"
          fontSize="22"
          fontFamily="'Noto Serif SC', serif"
          fontWeight="600"
        >
          楚 河
        </text>
        <text
          x={CELL_SIZE * 5.5}
          y={CELL_SIZE * 4.6}
          fill="var(--board-line)"
          fontSize="22"
          fontFamily="'Noto Serif SC', serif"
          fontWeight="600"
        >
          汉 界
        </text>
      </svg>

      {/* 棋子和交互层 */}
      <div className="relative" style={{ width: CELL_SIZE * 8, height: CELL_SIZE * 9 }}>
        {board.map((row, rowIndex) =>
          row.map((piece, colIndex) => (
            <div
              key={`cell-${rowIndex}-${colIndex}`}
              className="absolute flex items-center justify-center cursor-pointer"
              style={{
                width: CELL_SIZE,
                height: CELL_SIZE,
                left: colIndex * CELL_SIZE - CELL_SIZE / 2,
                top: rowIndex * CELL_SIZE - CELL_SIZE / 2,
              }}
              onClick={() => onCellClick(rowIndex, colIndex)}
            >
              {/* 可走位置标记 */}
              {isValidMove(rowIndex, colIndex) && !piece && (
                <div className="valid-move-marker" />
              )}
              {isValidMove(rowIndex, colIndex) && piece && (
                <div className="valid-move-marker capture" />
              )}
              
              {/* 棋子 */}
              {piece && (
                <ChessPiece
                  piece={piece}
                  isSelected={isSelected(rowIndex, colIndex)}
                  isInCheck={isCheckedKing(rowIndex, colIndex)}
                />
              )}
            </div>
          ))
        )}
      </div>
    </div>
  );
}
