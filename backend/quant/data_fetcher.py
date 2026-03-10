import ccxt.async_support as ccxt
import pandas as pd

class DataFetcher:
    """
    数据抓取模块
    使用 CCXT 异步库处理 API 请求以提高并发速度
    """
    def __init__(self, exchange_id='binance', api_key=None, secret=None):
        exchange_class = getattr(ccxt, exchange_id)
        self.exchange = exchange_class({
            'apiKey': api_key,
            'secret': secret,
            'enableRateLimit': True, # 开启内置的速率限制，防止被封IP
            'options': {
                'defaultType': 'spot' # 默认现货，可改为 'future' (合约)
            }
        })

    async def fetch_ohlcv(self, symbol, timeframe='15m', limit=100):
        """
        异步获取K线数据
        """
        try:
            ohlcv = await self.exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
            df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
            df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
            return df
        except ccxt.NetworkError as e:
            print(f"网络延迟/错误: {e}")
        except ccxt.ExchangeError as e:
            print(f"交易所API报错: {e}")
        except Exception as e:
            print(f"未知错误: {e}")
        return None
            
    async def get_balance(self, currency='USDT'):
        """
        获取账户余额
        """
        try:
            balance = await self.exchange.fetch_balance()
            return balance['free'].get(currency, 0)
        except Exception as e:
            print(f"获取余额失败: {e}")
            return 0

    async def close(self):
        """
        关闭异步会话
        """
        await self.exchange.close()
