import type { Move } from '@/types/chess';

interface MoveHistoryProps {
  moves: Move[];
}

export function MoveHistory({ moves }: MoveHistoryProps) {
  if (moves.length === 0) {
    return (
      <div className="bg-bg-secondary/80 backdrop-blur-sm rounded-xl p-4 shadow-xl border border-white/10 w-64">
        <h3 className="text-text-gold font-semibold mb-3 text-sm uppercase tracking-wider">
          走棋记录
        </h3>
        <div className="text-text-secondary text-sm">暂无走棋</div>
      </div>
    );
  }

  return (
    <div className="bg-bg-secondary/80 backdrop-blur-sm rounded-xl p-4 shadow-xl border border-white/10 w-64">
      <h3 className="text-text-gold font-semibold mb-3 text-sm uppercase tracking-wider">
        走棋记录
      </h3>
      <div className="max-h-64 overflow-y-auto space-y-1 custom-scrollbar">
        {moves.map((move, index) => (
          <div
            key={index}
            className={`text-sm py-1 px-2 rounded ${
              index % 2 === 0 ? 'bg-white/5' : ''
            }`}
          >
            <span className="text-text-secondary mr-2">{index + 1}.</span>
            <span
              className={
                move.piece.color === 'red' ? 'text-piece-red' : 'text-gray-300'
              }
            >
              {move.notation}
            </span>
            {move.captured && (
              <span className="text-yellow-500 ml-1">吃</span>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
