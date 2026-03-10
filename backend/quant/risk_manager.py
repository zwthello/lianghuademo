import numpy as np

class RiskManager:
    """
    风控模块 (核心)
    包含单笔止损、动态止盈、仓位管理(凯利公式)
    """
    def __init__(self, max_risk_per_trade=0.01):
        # 严格限制单笔亏损不超过账户总资金的 1%
        self.max_risk_per_trade = max_risk_per_trade 

    def calculate_position_size(self, total_capital, entry_price, stop_loss_price, win_rate=0.55, win_loss_ratio=1.5):
        """
        仓位管理：使用凯利公式（Kelly Criterion）的保守变体进行头寸计算
        f* = (bp - q) / b
        其中 f* 为下单比例，b 为赔率(盈亏比)，p 为胜率，q 为败率(1-p)
        """
        # 1. 基于 1% 绝对风险限制的仓位计算
        # 数学原理：如果触发止损，亏损金额 = 购买数量 * (入场价 - 止损价)
        # 我们要求：亏损金额 <= 总资金 * 1%
        risk_amount = total_capital * self.max_risk_per_trade
        risk_per_coin = abs(entry_price - stop_loss_price)
        
        if risk_per_coin == 0:
            return 0
            
        max_coins_by_risk = risk_amount / risk_per_coin
        
        # 2. 基于凯利公式的仓位计算
        # 数学原理：凯利公式旨在最大化长期对数财富增长率
        if win_loss_ratio <= 0:
            return 0
            
        b = win_loss_ratio # 赔率
        p = win_rate       # 胜率
        q = 1 - p          # 败率
        
        # 原始凯利比例
        kelly_fraction = (b * p - q) / b
        
        # 保守变体：半凯利 (Half-Kelly)
        # 数学原理：全凯利波动极大，实盘中通常采用半凯利或四分之一凯利来平滑资金曲线
        conservative_kelly = max(0, kelly_fraction / 2)
        
        # 凯利公式建议的资金量
        kelly_capital = total_capital * conservative_kelly
        max_coins_by_kelly = kelly_capital / entry_price
        
        # 3. 综合风控：取两者最小值，确保既符合凯利增长模型，又绝对不突破1%单笔亏损底线
        final_position_size = min(max_coins_by_risk, max_coins_by_kelly)
        
        return final_position_size

    def calculate_trailing_stop(self, current_price, atr, is_long, multiplier=2.0):
        """
        动态止盈：采用挂钩 ATR（平均真实波幅）的移动止盈逻辑 (Chandelier Exit 吊灯止损原理)
        数学原理：ATR反映了市场的绝对波动率。将止损/止盈设在当前价格之外的 N 倍 ATR 处，
        可以有效过滤掉市场的日常随机波动(噪音)，只有当价格发生趋势性反转突破波动区间时才平仓。
        """
        if is_long:
            # 多头：止损位随价格上涨而上移
            return current_price - (atr * multiplier)
        else:
            # 空头：止损位随价格下跌而下移
            return current_price + (atr * multiplier)
