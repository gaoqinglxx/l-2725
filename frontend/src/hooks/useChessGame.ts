import { useState, useCallback } from 'react';
import type { GameState, Position, GameMode } from '@/types/chess';
import * as api from '@/lib/api';

function createEmptyBoard(): GameState['board'] {
  return Array(10)
    .fill(null)
    .map(() => Array(9).fill(null));
}

export function useChessGame() {
  const [gameState, setGameState] = useState<GameState>({
    id: '',
    board: createEmptyBoard(),
    currentTurn: 'red',
    status: 'playing',
    isCheck: false,
    moveHistory: [],
    mode: 'pvp',
  });
  
  const [selectedPosition, setSelectedPosition] = useState<Position | null>(null);
  const [validMoves, setValidMoves] = useState<Position[]>([]);
  const [isAiThinking, setIsAiThinking] = useState(false);
  const [isOnline, setIsOnline] = useState(false);
  const [connectionError, setConnectionError] = useState<string | null>(null);

  const initGame = useCallback(async (mode: GameMode) => {
    setConnectionError(null);
    try {
      const response = await api.createGame(mode);
      if (response.success && response.data) {
        setGameState(response.data);
        setIsOnline(true);
      } else {
        setGameState(prev => ({
          ...prev,
          id: '',
          board: createEmptyBoard(),
          moveHistory: [],
          mode,
          status: 'playing',
          currentTurn: 'red',
          isCheck: false,
          checkedKing: undefined,
        }));
        setIsOnline(false);
        setConnectionError(response.error ?? '无法连接服务器，请确认后端已启动。');
      }
    } catch (error) {
      setGameState(prev => ({
        ...prev,
        id: '',
        board: createEmptyBoard(),
        moveHistory: [],
        mode,
        status: 'playing',
        currentTurn: 'red',
        isCheck: false,
        checkedKing: undefined,
      }));
      setIsOnline(false);
      setConnectionError(String(error));
    }
    setSelectedPosition(null);
    setValidMoves([]);
  }, []);

  const handleCellClick = useCallback(async (row: number, col: number) => {
    if (!isOnline || !gameState.id) {
      setConnectionError('服务器未连接，无法走棋。');
      return;
    }
    if (gameState.status !== 'playing') return;

    const clickedPiece = gameState.board[row][col];

    // 如果已经选中了一个棋子
    if (selectedPosition) {
      // 点击的是可走位置 - 执行移动
      if (validMoves.some(m => m.row === row && m.col === col)) {
        const response = await api.makeMove(gameState.id, selectedPosition, { row, col });
        if (response.success && response.data) {
          setGameState(response.data);
          setIsOnline(true);
          setConnectionError(null);
        } else {
          setIsOnline(false);
          setConnectionError(response.error ?? '走棋失败，请重试。');
        }
        setSelectedPosition(null);
        setValidMoves([]);
        return;
      }
      
      // 点击自己的另一个棋子 - 切换选中
      if (clickedPiece && clickedPiece.color === gameState.currentTurn) {
        setSelectedPosition({ row, col });
        const response = await api.getValidMoves(gameState.id, { row, col });
        if (response.success && response.data) {
          setValidMoves(response.data);
          setIsOnline(true);
          setConnectionError(null);
        } else {
          setValidMoves([]);
          setIsOnline(false);
          setConnectionError(response.error ?? '无法获取可走位置。');
        }
        return;
      }

      // 点击空位或对方棋子但不是有效位置 - 取消选中
      setSelectedPosition(null);
      setValidMoves([]);
      return;
    }

    // 没有选中棋子，点击自己的棋子
    if (clickedPiece && clickedPiece.color === gameState.currentTurn) {
      setSelectedPosition({ row, col });
      const response = await api.getValidMoves(gameState.id, { row, col });
      if (response.success && response.data) {
        setValidMoves(response.data);
        setIsOnline(true);
        setConnectionError(null);
      } else {
        setValidMoves([]);
        setIsOnline(false);
        setConnectionError(response.error ?? '无法获取可走位置。');
      }
    }
  }, [gameState, selectedPosition, validMoves, isOnline]);

  const handleUndo = useCallback(async () => {
    if (!isOnline || !gameState.id) {
      setConnectionError('服务器未连接，无法悔棋。');
      return;
    }
    if (gameState.moveHistory.length === 0) return;
    
    const response = await api.undoMove(gameState.id);
    if (response.success && response.data) {
      setGameState(response.data);
      setIsOnline(true);
      setConnectionError(null);
    } else {
      setIsOnline(false);
      setConnectionError(response.error ?? '悔棋失败，请重试。');
    }
    setSelectedPosition(null);
    setValidMoves([]);
  }, [gameState, isOnline]);

  const handleAiMove = useCallback(async () => {
    if (!isOnline || !gameState.id) {
      setConnectionError('服务器未连接，无法请求 AI 走棋。');
      return;
    }
    if (gameState.mode !== 'pve' || gameState.currentTurn !== 'black') return;
    
    setIsAiThinking(true);
    
    try {
      const response = await api.requestAiMove(gameState.id);
      if (response.success && response.data) {
        setGameState(response.data);
        setIsOnline(true);
        setConnectionError(null);
      } else {
        setIsOnline(false);
        setConnectionError(response.error ?? 'AI 走棋失败，请重试。');
      }
    } catch (error) {
      setIsOnline(false);
      setConnectionError(String(error));
    } finally {
      setIsAiThinking(false);
    }
  }, [gameState, isOnline]);

  return {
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
  };
}
