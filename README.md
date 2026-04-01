# 中国象棋 Chinese Chess

基于 Python + React 的在线中国象棋游戏

## 1. How to Run

```bash
docker compose up --build -d
```

## 2. Services

| 服务 | 地址 | 说明 |
|------|------|------|
| 前端 | http://localhost:8083 | 游戏主界面 |
| API | http://localhost:8082 | 后端接口 |
| 健康检查 | http://localhost:8082/api/health | API 状态检测 |

## 3. 测试账号

本项目为单机游戏，无需账号登录。

## 4. 题目内容

```
创建Python中国象棋游戏
```

### 实现功能

- ✅ 标准 10×9 中国象棋棋盘
- ✅ 完整象棋规则引擎（将/士/象/马/车/炮/兵）
- ✅ 人人对战模式
- ✅ 人机对战模式（基础 AI）
- ✅ 悔棋功能
- ✅ 将军/绝杀检测
- ✅ 胜负判定

## 5. API 模拟与切换指南

### 当前实现

本项目实现了完整的后端 API 服务，无需 Mock：

| 端点 | 方法 | 说明 |
|------|------|------|
| `/api/health` | GET | 健康检查 |
| `/api/game/new` | POST | 创建新游戏 |
| `/api/game/{id}` | GET | 获取游戏状态 |
| `/api/game/{id}/move` | POST | 执行走棋 |
| `/api/game/{id}/undo` | POST | 悔棋 |
| `/api/game/{id}/valid-moves` | GET | 获取有效走法 |
| `/api/game/{id}/ai-move` | POST | AI 走棋 |

### AI 升级说明

当前 AI 采用简单随机策略（优先吃子）。如需升级为更智能的 AI，可修改 `backend/chess_engine.py` 中的 `get_ai_move()` 方法，实现：

- Minimax 算法 + Alpha-Beta 剪枝
- 局面评估函数（棋子价值、位置权重）
- 开局库 / 残局库

---

## 技术栈

- **后端**: Python 3.11 + FastAPI + Pydantic
- **前端**: React 18 + TypeScript + Vite + TailwindCSS
- **部署**: Docker + Nginx
