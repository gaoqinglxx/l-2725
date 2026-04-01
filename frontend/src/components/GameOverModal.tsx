import type { GameStatus, GameMode } from '@/types/chess';

interface GameOverModalProps {
  status: GameStatus;
  onNewGame: (mode: GameMode) => void;
}

export function GameOverModal({ status, onNewGame }: GameOverModalProps) {
  if (status === 'playing') return null;

  const getMessage = () => {
    switch (status) {
      case 'red_wins':
        return { title: '红方获胜！', emoji: '🏆', color: 'text-piece-red' };
      case 'black_wins':
        return { title: '黑方获胜！', emoji: '🏆', color: 'text-gray-200' };
      case 'draw':
        return { title: '和棋！', emoji: '🤝', color: 'text-text-gold' };
      default:
        return { title: '', emoji: '', color: '' };
    }
  };

  const { title, emoji, color } = getMessage();

  return (
    <div className="fixed inset-0 bg-black/60 backdrop-blur-sm flex items-center justify-center z-50 animate-fadeIn">
      <div className="bg-bg-secondary rounded-2xl p-8 shadow-2xl border border-white/20 text-center transform animate-scaleIn">
        <div className="text-6xl mb-4">{emoji}</div>
        <h2 className={`text-3xl font-bold mb-6 ${color}`}>{title}</h2>
        <div className="space-x-4">
          <button
            className="btn-primary"
            onClick={() => onNewGame('pvp')}
          >
            人人对战
          </button>
          <button
            className="btn-secondary"
            onClick={() => onNewGame('pve')}
          >
            人机对战
          </button>
        </div>
      </div>
      
      <style>{`
        @keyframes fadeIn {
          from { opacity: 0; }
          to { opacity: 1; }
        }
        @keyframes scaleIn {
          from { transform: scale(0.8); opacity: 0; }
          to { transform: scale(1); opacity: 1; }
        }
        .animate-fadeIn {
          animation: fadeIn 0.3s ease-out;
        }
        .animate-scaleIn {
          animation: scaleIn 0.3s ease-out;
        }
      `}</style>
    </div>
  );
}
