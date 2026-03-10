from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import asyncio

app = FastAPI()

# 允许跨域请求，方便前端Vue本地调试
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class APIKeys(BaseModel):
    apiKey: str
    secret: str
    symbol: str = "BTC/USDT"

bot_status = {
    "is_running": False,
    "api_key": "",
    "secret": "",
    "symbol": "BTC/USDT",
    "logs": ["系统初始化完成，等待配置API Key..."]
}

@app.post("/api/settings")
async def save_settings(keys: APIKeys):
    bot_status["api_key"] = keys.apiKey
    bot_status["secret"] = keys.secret
    bot_status["symbol"] = keys.symbol
    bot_status["logs"].append(f"已保存交易对: {keys.symbol} 的配置。")
    return {"message": "Settings saved successfully"}

@app.post("/api/start")
async def start_bot():
    if not bot_status["api_key"] or not bot_status["secret"]:
        raise HTTPException(status_code=400, detail="请先配置API Key和Secret")
    bot_status["is_running"] = True
    bot_status["logs"].append("量化机器人已启动，开始监控行情...")
    # 实际应用中这里会启动一个后台异步任务 asyncio.create_task(trading_loop())
    return {"message": "Bot started"}

@app.post("/api/stop")
async def stop_bot():
    bot_status["is_running"] = False
    bot_status["logs"].append("量化机器人已停止。")
    return {"message": "Bot stopped"}

@app.get("/api/status")
async def get_status():
    return bot_status

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
