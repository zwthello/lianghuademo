import pandas as pd
import pandas_ta as ta

class Strategy:
    """
    信号计算模块
    采用“趋势跟踪+平均回归”复合模型
    """
    def __init__(self):
        pass

    def analyze(self, df: pd.DataFrame):
        """
        分析K线数据，生成交易信号
        使用 15 分钟 K 线，结合 EMA 交叉（20/50）作为趋势过滤，并利用 RSI 底背离作为入场信号。
        """
        if df is None or len(df) < 50:
            return None
            
        # 1. 计算EMA 20和50 (趋势过滤)
        df['ema_20'] = ta.ema(df['close'], length=20)
        df['ema_50'] = ta.ema(df['close'], length=50)
        
        # 2. 计算RSI (平均回归/超买超卖)
        df['rsi'] = ta.rsi(df['close'], length=14)
        
        # 3. 计算ATR用于风控模块的动态止盈止损
        df['atr'] = ta.atr(df['high'], df['low'], df['close'], length=14)
        
        # 趋势过滤：EMA20 > EMA50 视为多头趋势
        is_uptrend = df['ema_20'].iloc[-1] > df['ema_50'].iloc[-1]
        is_downtrend = df['ema_20'].iloc[-1] < df['ema_50'].iloc[-1]
        
        # RSI底背离简化判断：价格创新低，但RSI未创新低 
        # (这里为了原型演示，使用 RSI 从超卖区<30 向上拐头作为简化入场信号)
        rsi_current = df['rsi'].iloc[-1]
        rsi_prev = df['rsi'].iloc[-2]
        is_rsi_buy = rsi_prev < 30 and rsi_current > rsi_prev
        is_rsi_sell = rsi_prev > 70 and rsi_current < rsi_prev
        
        signal = 0 # 0: 观望, 1: 做多, -1: 做空
        
        # 复合逻辑：在多头趋势中，寻找RSI超卖反弹做多
        if is_uptrend and is_rsi_buy:
            signal = 1
            
        # 复合逻辑：在空头趋势中，寻找RSI超买回落做空
        if is_downtrend and is_rsi_sell:
            signal = -1
            
        return {
            'signal': signal,
            'atr': df['atr'].iloc[-1],
            'close': df['close'].iloc[-1],
            'timestamp': df['timestamp'].iloc[-1]
        }
