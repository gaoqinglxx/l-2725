import type { GameState, Position, GameMode, ApiResponse } from '@/types/chess';

const API_BASE = '/api';

export async function createGame(mode: GameMode): Promise<ApiResponse<GameState>> {
  try {
    const response = await fetch(`${API_BASE}/game/new`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ mode }),
    });
    const data = await response.json();
    return { success: true, data };
  } catch (error) {
    return { success: false, error: String(error) };
  }
}

export async function getGame(gameId: string): Promise<ApiResponse<GameState>> {
  try {
    const response = await fetch(`${API_BASE}/game/${gameId}`);
    const data = await response.json();
    return { success: true, data };
  } catch (error) {
    return { success: false, error: String(error) };
  }
}

export async function makeMove(
  gameId: string,
  from: Position,
  to: Position
): Promise<ApiResponse<GameState>> {
  try {
    const response = await fetch(`${API_BASE}/game/${gameId}/move`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ from, to }),
    });
    const data = await response.json();
    if (!response.ok) {
      return { success: false, error: data.detail || 'Invalid move' };
    }
    return { success: true, data };
  } catch (error) {
    return { success: false, error: String(error) };
  }
}

export async function undoMove(gameId: string): Promise<ApiResponse<GameState>> {
  try {
    const response = await fetch(`${API_BASE}/game/${gameId}/undo`, {
      method: 'POST',
    });
    const data = await response.json();
    return { success: true, data };
  } catch (error) {
    return { success: false, error: String(error) };
  }
}

export async function getValidMoves(
  gameId: string,
  position: Position
): Promise<ApiResponse<Position[]>> {
  try {
    const response = await fetch(
      `${API_BASE}/game/${gameId}/valid-moves?row=${position.row}&col=${position.col}`
    );
    const data = await response.json();
    return { success: true, data };
  } catch (error) {
    return { success: false, error: String(error) };
  }
}

export async function requestAiMove(gameId: string): Promise<ApiResponse<GameState>> {
  try {
    const response = await fetch(`${API_BASE}/game/${gameId}/ai-move`, {
      method: 'POST',
    });
    const data = await response.json();
    return { success: true, data };
  } catch (error) {
    return { success: false, error: String(error) };
  }
}

export async function healthCheck(): Promise<boolean> {
  try {
    const response = await fetch(`${API_BASE}/health`);
    return response.ok;
  } catch {
    return false;
  }
}
