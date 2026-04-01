import { useEffect } from 'react';
import { ChessBoard } from './components/ChessBoard';
import { GameControls } from './components/GameControls';
import { MoveHistory } from './components/MoveHistory';
import { GameOverModal } from './components/GameOverModal';
import { useChessGame } from './hooks/useChessGame';

function App() {
  const {
    gameState,
    selectedPosition,
    validMoves,
    isAiThinking,
    isOnline,
    connectionError,
    initGame,
    handleCellClick,
    handleUndo,
    handleAiMove,
  } = useChessGame();

  useEffect(() => {
    initGame('pvp');
  }, [initGame]);

  // Auto AI move in PvE mode
  useEffect(() => {
    if (
      gameState.mode === 'pve' &&
      isOnline &&
      gameState.currentTurn === 'black' &&
      gameState.status === 'playing' &&
      !isAiThinking
    ) {
      const timer = setTimeout(() => {
        handleAiMove();
      }, 800);
      return () => clearTimeout(timer);
    }
  }, [gameState.mode, gameState.currentTurn, gameState.status, isAiThinking, isOnline, handleAiMove]);

  const checkedKingPosition = gameState.isCheck && gameState.checkedKing
    ? gameState.checkedKing
    : null;

  return (
    <div className="min-h-screen flex flex-col">
      {/* Header */}
      <header className="py-6 text-center">
        <h1 className="text-4xl font-bold text-text-gold font-piece tracking-wider">
          中国象棋
        </h1>
        <p className="text-text-secondary mt-2 text-sm">
          Chinese Chess · Xiangqi
        </p>
      </header>

      {connectionError && (
        <div className="mx-auto mb-4 w-full max-w-3xl px-4">
          <div className="rounded-lg border border-red-400/30 bg-red-500/10 px-4 py-2 text-sm text-red-200">
            {connectionError}
          </div>
        </div>
      )}

      {/* Main Content */}
      <main className="flex-1 flex items-center justify-center px-4 pb-8">
        <div className="flex flex-col lg:flex-row items-center lg:items-start gap-8">
          {/* Left Panel - Move History */}
          <div className="hidden lg:block">
            <MoveHistory moves={gameState.moveHistory} />
          </div>

          {/* Chess Board */}
          <ChessBoard
            board={gameState.board}
            selectedPosition={selectedPosition}
            validMoves={validMoves}
            checkedKingPosition={checkedKingPosition}
            onCellClick={handleCellClick}
          />

          {/* Right Panel - Controls */}
          <GameControls
            currentTurn={gameState.currentTurn}
            status={gameState.status}
            isCheck={gameState.isCheck}
            mode={gameState.mode}
            canUndo={gameState.moveHistory.length > 0}
            onNewGame={initGame}
            onUndo={handleUndo}
            onAiMove={handleAiMove}
            isAiThinking={isAiThinking}
          />
        </div>
      </main>

      {/* Mobile Move History */}
      <div className="lg:hidden px-4 pb-8">
        <MoveHistory moves={gameState.moveHistory} />
      </div>

      {/* Footer */}
      <footer className="py-4 text-center text-text-secondary text-sm border-t border-white/10">
        <p>红先黑后 · 将死对方为胜</p>
      </footer>

      {/* Game Over Modal */}
      <GameOverModal status={gameState.status} onNewGame={initGame} />
    </div>
  );
}

export default App;
