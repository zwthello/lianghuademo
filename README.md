# 量化交易系统 (趋势跟踪 + 平均回归)

这是一个前后端分离的本地部署量化交易系统原型。

## 架构说明
- **前端 (`frontend/`)**: Vue 3 + Element Plus + Vite (纯 JS 实现)
- **后端 (`backend/`)**: Python + FastAPI + CCXT + Pandas-TA

## 核心策略与风控
- **策略**: 15分钟K线，EMA(20/50)趋势过滤 + RSI底背离入场。
- **风控**: 
  - 严格1%单笔止损
  - ATR动态移动止盈
  - 凯利公式(Kelly Criterion)保守变体仓位管理

---

## 🚀 安装与运行教程

### 1. 后端部署 (Python)
请确保你已安装 Python 3.9+。

```bash
# 进入后端目录
cd backend

# (可选) 创建虚拟环境
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 启动后端服务 (运行在 http://127.0.0.1:8000)
python main.py
```

### 2. 前端部署 (Node.js)
请确保你已安装 Node.js (推荐 v18+)。

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动前端开发服务器
npm run dev
```

### 3. 使用说明
1. 启动前后端后，打开浏览器访问前端地址 (通常是 `http://localhost:8080` 或 `http://localhost:5173`)。
2. 在界面中输入你的 **Binance API Key** 和 **Secret Key**。
3. 点击“保存配置”，然后点击“启动实盘机器人”。
4. 可以在下方的日志窗口查看运行状态。

> **注意**: 本代码为原型演示，实盘交易具有极高风险，请先在测试网(Testnet)或使用小额资金进行测试！代码中的风控逻辑已在 `backend/quant/risk_manager.py` 中进行了详细的数学原理注释。
