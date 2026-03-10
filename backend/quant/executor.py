import ccxt.async_support as ccxt

class Executor:
    """
    执行器模块
    负责与交易所交互，下达真实订单，并处理异常
    """
    def __init__(self, exchange_id='binance', api_key=None, secret=None):
        exchange_class = getattr(ccxt, exchange_id)
        self.exchange = exchange_class({
            'apiKey': api_key,
            'secret': secret,
            'enableRateLimit': True,
        })

    async def execute_order(self, symbol, side, amount, order_type='market', price=None):
        """
        执行订单，包含完善的异常处理机制
        """
        try:
            if order_type == 'market':
                order = await self.exchange.create_market_order(symbol, side, amount)
            else:
                order = await self.exchange.create_limit_order(symbol, side, amount, price)
            print(f"订单执行成功: {side} {amount} {symbol}")
            return order
            
        except ccxt.InsufficientFunds as e:
            print(f"[余额不足告警] 无法执行订单: {e}")
        except ccxt.NetworkError as e:
            print(f"[网络延迟告警] 连接交易所失败: {e}")
        except ccxt.InvalidOrder as e:
            print(f"[订单无效] 参数错误或精度不匹配: {e}")
        except ccxt.ExchangeError as e:
            print(f"[API报错] 交易所拒绝请求: {e}")
        except Exception as e:
            print(f"[未知异常] {e}")
            
        return None

    async def close(self):
        await self.exchange.close()
