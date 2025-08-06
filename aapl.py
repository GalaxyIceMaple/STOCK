import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# 获取数据
df = yf.download('AAPL', start='2022-01-01', end='2023-01-01')
df['MA20'] = df['Close'].rolling(window=20).mean()
df['std'] = df['Close'].rolling(window=20).std()

# 策略信号
df['z_score'] = (df['Close'] - df['MA20']) / df['std']
df['signal'] = 0
df.loc[df['z_score'] < -1, 'signal'] = 1   # 买入
df.loc[df['z_score'] > 1, 'signal'] = -1   # 卖出
df['position'] = df['signal'].shift()

# 收益计算
df['daily_return'] = df['Close'].pct_change()
df['strategy_return'] = df['position'] * df['daily_return']

# 画图
df[['daily_return', 'strategy_return']].cumsum().plot(title='策略累计收益')
plt.show()
