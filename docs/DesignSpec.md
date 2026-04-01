# 设计规范 - 中国象棋

## 1. 设计理念

**风格定位**: 东方雅韵 × 现代极简

融合传统中国象棋的文化底蕴与现代 UI 设计语言，打造一款既有古典韵味又具备现代交互体验的象棋游戏。

**核心关键词**: 沉稳、典雅、专注、流畅

## 2. 色彩系统

### 主色调

```css
:root {
  /* 棋盘木色 */
  --board-primary: #D4A574;
  --board-secondary: #C4956A;
  --board-line: #8B4513;
  
  /* 棋子颜色 */
  --piece-red: #C41E3A;
  --piece-red-dark: #8B0000;
  --piece-black: #1C1C1C;
  --piece-black-light: #333333;
  
  /* 背景 */
  --bg-primary: #1A1A2E;
  --bg-secondary: #16213E;
  --bg-accent: #0F3460;
  
  /* 文字 */
  --text-primary: #F5F5F5;
  --text-secondary: #A0A0A0;
  --text-gold: #D4AF37;
  
  /* 交互 */
  --highlight-move: rgba(76, 175, 80, 0.5);
  --highlight-selected: rgba(255, 215, 0, 0.4);
  --highlight-check: rgba(255, 0, 0, 0.4);
}
```

### 语义色

| 用途 | 颜色 | 说明 |
|------|------|------|
| 红方 | #C41E3A | 传统中国红 |
| 黑方 | #1C1C1C | 墨黑 |
| 可走位置 | #4CAF50 | 绿色高亮 |
| 选中状态 | #FFD700 | 金色光晕 |
| 将军警告 | #FF4444 | 警示红 |

## 3. 字体系统

### 字体选择

```css
/* 棋子字体 - 楷书风格 */
--font-piece: 'Noto Serif SC', 'KaiTi', serif;

/* 界面字体 */
--font-ui: 'Noto Sans SC', 'PingFang SC', sans-serif;

/* 数字/计时器 */
--font-mono: 'JetBrains Mono', monospace;
```

### 字号规范

| 用途 | 大小 | 字重 |
|------|------|------|
| 棋子文字 | 28px | 700 |
| 标题 | 24px | 600 |
| 正文 | 16px | 400 |
| 辅助文字 | 14px | 400 |

## 4. 棋盘设计

### 尺寸规范

- 棋盘格子: 60px × 60px
- 棋子直径: 52px
- 棋盘内边距: 30px
- 线条粗细: 1.5px

### 视觉效果

- 棋盘背景: 仿木纹渐变纹理
- 线条: 深棕色，带微弱阴影
- 楚河汉界: 居中显示，书法字体
- 九宫格: 斜线连接

## 5. 棋子设计

### 样式规范

```css
.chess-piece {
  width: 52px;
  height: 52px;
  border-radius: 50%;
  font-size: 28px;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: transform 0.15s ease, box-shadow 0.15s ease;
  box-shadow: 
    0 2px 4px rgba(0,0,0,0.3),
    inset 0 1px 0 rgba(255,255,255,0.2);
}

.chess-piece.red {
  background: linear-gradient(145deg, #D4453A, #C41E3A);
  color: #FFE4C4;
  border: 2px solid #8B0000;
}

.chess-piece.black {
  background: linear-gradient(145deg, #333333, #1C1C1C);
  color: #E8E8E8;
  border: 2px solid #000000;
}

.chess-piece:hover {
  transform: scale(1.08);
  box-shadow: 0 4px 12px rgba(0,0,0,0.4);
}

.chess-piece.selected {
  box-shadow: 0 0 0 4px var(--highlight-selected);
}
```

## 6. 交互动效

### 动画参数

| 交互 | 时长 | 缓动 |
|------|------|------|
| 棋子选中 | 150ms | ease-out |
| 棋子移动 | 200ms | ease-in-out |
| 悬停放大 | 150ms | ease |
| 提示闪烁 | 600ms | ease-in-out |

### 关键动效

1. **选中棋子**: 金色光晕脉冲
2. **可走位置**: 绿色圆点标记
3. **移动过程**: 平滑位移动画
4. **将军提示**: 将/帅边框红色闪烁
5. **胜负弹窗**: 从中心缩放展开

## 7. 布局结构

```
┌─────────────────────────────────────────────┐
│                  HEADER                      │
│            中国象棋 Chinese Chess            │
├─────────────────────────────────────────────┤
│  ┌─────────┐  ┌───────────────┐  ┌────────┐ │
│  │ 黑方信息 │  │               │  │ 游戏   │ │
│  │         │  │               │  │ 控制   │ │
│  └─────────┘  │    棋 盘      │  │        │ │
│               │               │  │ 新局   │ │
│               │               │  │ 悔棋   │ │
│  ┌─────────┐  │               │  │ AI    │ │
│  │ 红方信息 │  │               │  │        │ │
│  │         │  └───────────────┘  └────────┘ │
│  └─────────┘                                 │
├─────────────────────────────────────────────┤
│                  FOOTER                      │
└─────────────────────────────────────────────┘
```

## 8. 响应式断点

| 断点 | 宽度 | 调整 |
|------|------|------|
| Desktop | ≥1024px | 完整三栏布局 |
| Tablet | 768-1023px | 控制面板下移 |
| Mobile | <768px | 垂直堆叠布局 |

## 9. 组件清单

1. **ChessBoard** - 棋盘主体
2. **ChessPiece** - 棋子组件
3. **GameControls** - 游戏控制面板
4. **PlayerInfo** - 玩家信息展示
5. **GameStatus** - 游戏状态提示
6. **MoveHistory** - 走棋历史
7. **GameOverModal** - 胜负弹窗
