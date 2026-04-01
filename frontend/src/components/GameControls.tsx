import type { GameMode, GameStatus, PieceColor } from '@/types/chess';

interface GameControlsProps {
  currentTurn: PieceColor;
  status: GameStatus;
  isCheck: boolean;
  mode: GameMode;
  canUndo: boolean;
  onNewGame: (mode: GameMode) => void;
  onUndo: () => void;
  onAiMove: () => void;
  isAiThinking?: boolean;
}

export function GameControls({
  currentTurn,
  status,
  isCheck,
  mode,
  canUndo,
  onNewGame,
  onUndo,
  onAiMove,
  isAiThinking,
}: GameControlsProps) {
  const getStatusText = () => {
    if (status === 'red_wins') return '红方获胜！';
    if (status === 'black_wins') return '黑方获胜！';
    if (status === 'draw') return '和棋！';
    if (isCheck) return `将军！${currentTurn === 'red' ? '红方' : '黑方'}请应将`;
    return `${currentTurn === 'red' ? '红方' : '黑方'}走棋`;
  };

  const statusClass = () => {
    if (status !== 'playing') return 'text-text-gold';
    if (isCheck) return 'text-red-400';
    return currentTurn === 'red' ? 'text-piece-red' : 'text-gray-300';
  };

  return (
    <div className="bg-bg-secondary/80 backdrop-blur-sm rounded-xl p-6 shadow-xl border border-white/10 w-64">
      {/* 游戏状态 */}
      <div className="mb-6">
        <h3 className="text-text-gold font-semibold mb-2 text-sm uppercase tracking-wider">
          游戏状态
        </h3>
        <div className={`text-xl font-bold ${statusClass()}`}>
          {getStatusText()}
        </div>
      </div>

      {/* 当前回合指示器 */}
      {status === 'playing' && (
        <div className="mb-6 flex items-center gap-3">
          <div
            className={`w-8 h-8 rounded-full ${
              currentTurn === 'red'
                ? 'bg-gradient-to-br from-red-400 to-red-600'
                : 'bg-gradient-to-br from-gray-400 to-gray-600'
            } shadow-lg`}
          />
          <span className="text-sm text-text-secondary">
            {currentTurn === 'red' ? '红方' : '黑方'}执棋
          </span>
        </div>
      )}

      {/* 控制按钮 */}
      <div className="space-y-3">
        <button
          className={`w-full ${mode === 'pvp' ? 'btn-primary ring-2 ring-text-gold' : 'btn-secondary'}`}
          onClick={() => onNewGame('pvp')}
        >
          🎮 人人对战
        </button>
        
        <button
          className={`w-full ${mode === 'pve' ? 'btn-primary ring-2 ring-text-gold' : 'btn-secondary'}`}
          onClick={() => onNewGame('pve')}
        >
          🤖 人机对战
        </button>

        {mode === 'pve' && status === 'playing' && currentTurn === 'black' && (
          <button
            className="btn-secondary w-full"
            onClick={onAiMove}
            disabled={isAiThinking}
          >
            {isAiThinking ? (
              <span className="flex items-center justify-center gap-2">
                <span className="animate-spin">⏳</span> AI思考中...
              </span>
            ) : (
              '🎯 AI 走棋'
            )}
          </button>
        )}

        <button
          className="btn-secondary w-full"
          onClick={onUndo}
          disabled={!canUndo}
        >
          ↩️ 悔棋
        </button>
      </div>

      {/* 游戏模式 */}
      <div className="mt-6 pt-4 border-t border-white/10">
        <div className="text-xs text-text-secondary">
          当前模式: {mode === 'pvp' ? '人人对战' : '人机对战'}
        </div>
      </div>
    </div>
  );
}
