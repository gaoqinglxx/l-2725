import type { Piece } from '@/types/chess';
import { getPieceName } from '@/types/chess';

interface ChessPieceProps {
  piece: Piece;
  isSelected?: boolean;
  isInCheck?: boolean;
  onClick?: () => void;
}

export function ChessPiece({ piece, isSelected, isInCheck, onClick }: ChessPieceProps) {
  const name = getPieceName(piece);
  
  const classNames = [
    'chess-piece',
    piece.color,
    isSelected && 'selected',
    isInCheck && 'in-check',
  ].filter(Boolean).join(' ');

  return (
    <div className={classNames} onClick={onClick}>
      {name}
    </div>
  );
}
