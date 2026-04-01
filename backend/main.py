"""
中国象棋后端 API
FastAPI 实现
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import uuid

from models import (
    GameState, GameStatus, GameMode, Position,
    NewGameRequest, MoveRequest, PieceColor
)
from chess_engine import ChessEngine


app = FastAPI(
    title="中国象棋 API",
    description="Chinese Chess Game API",
    version="1.0.0"
)

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 游戏存储
games: dict[str, tuple[ChessEngine, GameMode]] = {}


def engine_to_state(game_id: str, engine: ChessEngine, mode: GameMode) -> GameState:
    """将引擎状态转换为 API 响应"""
    return GameState(
        id=game_id,
        board=engine.board,
        currentTurn=engine.current_turn,
        status=engine.status,
        isCheck=engine.is_check,
        checkedKing=engine.checked_king_pos,
        moveHistory=engine.move_history,
        mode=mode
    )


@app.get("/api/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy", "service": "chinese-chess-api"}


@app.post("/api/game/new", response_model=GameState)
async def create_game(request: NewGameRequest):
    """创建新游戏"""
    game_id = str(uuid.uuid4())[:8]
    engine = ChessEngine()
    games[game_id] = (engine, request.mode)
    return engine_to_state(game_id, engine, request.mode)


@app.get("/api/game/{game_id}", response_model=GameState)
async def get_game(game_id: str):
    """获取游戏状态"""
    if game_id not in games:
        raise HTTPException(status_code=404, detail="Game not found")
    engine, mode = games[game_id]
    return engine_to_state(game_id, engine, mode)


@app.post("/api/game/{game_id}/move", response_model=GameState)
async def make_move(game_id: str, request: MoveRequest):
    """执行走棋"""
    if game_id not in games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    engine, mode = games[game_id]
    
    if engine.status != GameStatus.PLAYING:
        raise HTTPException(status_code=400, detail="Game is over")
    
    success = engine.make_move(request.from_pos, request.to_pos)
    if not success:
        raise HTTPException(status_code=400, detail="Invalid move")
    
    return engine_to_state(game_id, engine, mode)


@app.post("/api/game/{game_id}/undo", response_model=GameState)
async def undo_move(game_id: str):
    """悔棋 - 人机对战模式下退两步"""
    if game_id not in games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    engine, mode = games[game_id]
    
    if len(engine.move_history) == 0:
        raise HTTPException(status_code=400, detail="No moves to undo")
    
    # 人机对战模式：退两步（用户的一步 + AI 的一步）
    if mode == GameMode.PVE and len(engine.move_history) >= 2:
        engine.undo_move()  # 撤销 AI 的走棋
        engine.undo_move()  # 撤销用户的走棋
    else:
        # 人人对战或只有一步时：退一步
        engine.undo_move()
    
    return engine_to_state(game_id, engine, mode)


@app.get("/api/game/{game_id}/valid-moves", response_model=list[Position])
async def get_valid_moves(game_id: str, row: int, col: int):
    """获取有效走法"""
    if game_id not in games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    engine, _ = games[game_id]
    pos = Position(row=row, col=col)
    return engine.get_valid_moves(pos)


@app.post("/api/game/{game_id}/ai-move", response_model=GameState)
async def ai_move(game_id: str):
    """AI 走棋"""
    if game_id not in games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    engine, mode = games[game_id]
    
    if mode != GameMode.PVE:
        raise HTTPException(status_code=400, detail="Not a PvE game")
    
    if engine.status != GameStatus.PLAYING:
        raise HTTPException(status_code=400, detail="Game is over")
    
    if engine.current_turn != PieceColor.BLACK:
        raise HTTPException(status_code=400, detail="Not AI's turn")
    
    move = engine.get_ai_move()
    if not move:
        raise HTTPException(status_code=400, detail="No valid moves for AI")
    
    from_pos, to_pos = move
    engine.make_move(from_pos, to_pos)
    
    return engine_to_state(game_id, engine, mode)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
