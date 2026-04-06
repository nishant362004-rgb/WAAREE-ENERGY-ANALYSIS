
# stock analysis of waaree energy share


# 1. IMPORT LIBRARIES

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import yfinance as yf


# 2. LOAD DATA

stock = "WAAREEENER.NS"
data = yf.download(stock, start="2021-01-01", end="2026-01-01")

data.columns = data.columns.map(lambda x: x[0] if isinstance(x, tuple) else x)
data.reset_index(inplace=True)


# 3. DATE & MONTH

data['Date'] = pd.to_datetime(data['Date'])
data['Month'] = data['Date'].dt.strftime('%Y-%m')


# 4. MONTHLY DATA

monthly = data.groupby('Month').agg({
    'Close': 'mean',
    'High': 'max',
    'Low': 'min',
    'Volume': 'sum'
}).reset_index()

data['Returns'] = data['Close'].pct_change()


# 5. MACD

ema12 = data['Close'].ewm(span=12).mean()
ema26 = data['Close'].ewm(span=26).mean()

data['MACD'] = ema12 - ema26
data['Signal'] = data['MACD'].ewm(span=9).mean()

# 6. SUPPORT & RESISTANCE

support = data['Low'].min()
resistance = data['High'].max()


# 7. BUY / SELL MONTHS

monthly['Returns'] = monthly['Close'].pct_change()

buy_months = (monthly['Returns'] > 0).sum()
sell_months = (monthly['Returns'] < 0).sum()

fig, axs = plt.subplots(3, 2, figsize=(20, 16))

# Better spacing
fig.tight_layout(pad=4.0)
plt.subplots_adjust(hspace=0.6, wspace=0.3)

# Reduce number of x-axis labels (VERY IMPORTANT FIX)
step = max(len(monthly) // 10, 1)

# 1. Price Trend
axs[0, 0].plot(data['Date'], data['Close'], color='blue', linewidth=2, label='Closing Price')
axs[0, 0].set_title("5-Year Price Trend")
axs[0, 0].set_xlabel("Date")
axs[0, 0].set_ylabel("Price")
axs[0, 0].legend()
axs[0, 0].grid(True)

# 2. High-Low Pattern
axs[0, 1].plot(monthly['Month'], monthly['High'], color='green', label='High Price')
axs[0, 1].plot(monthly['Month'], monthly['Low'], color='red', label='Low Price')
axs[0, 1].set_title("Monthly High-Low Pattern")
axs[0, 1].set_xlabel("Month")
axs[0, 1].set_ylabel("Price")
axs[0, 1].set_xticks(range(0, len(monthly), step))
axs[0, 1].set_xticklabels(monthly['Month'][::step], rotation=45)
axs[0, 1].legend()
axs[0, 1].grid(True)

# 3. Volume
axs[1, 0].bar(range(len(monthly)), monthly['Volume'], color='purple', label='Volume')
axs[1, 0].set_title("Monthly Trading Volume")
axs[1, 0].set_xlabel("Month")
axs[1, 0].set_ylabel("Volume")
axs[1, 0].set_xticks(range(0, len(monthly), step))
axs[1, 0].set_xticklabels(monthly['Month'][::step], rotation=45)
axs[1, 0].legend()
axs[1, 0].grid(True)

# 4. MACD
axs[1, 1].plot(data['Date'], data['MACD'], color='blue', label='MACD')
axs[1, 1].plot(data['Date'], data['Signal'], color='red', label='Signal')
axs[1, 1].set_title("MACD Indicator")
axs[1, 1].set_xlabel("Date")
axs[1, 1].set_ylabel("Value")
axs[1, 1].legend()
axs[1, 1].grid(True)

# 5. Support & Resistance
axs[2, 0].plot(data['Date'], data['Close'], color='black', label='Price')
axs[2, 0].axhline(support, color='green', linestyle='--', label='Support Level')
axs[2, 0].axhline(resistance, color='red', linestyle='--', label='Resistance Level')
axs[2, 0].set_title("Support and Resistance Levels")
axs[2, 0].set_xlabel("Date")
axs[2, 0].set_ylabel("Price")
axs[2, 0].legend()
axs[2, 0].grid(True)

# 6. Returns Distribution
sns.histplot(data['Returns'].dropna(), bins=40, ax=axs[2, 1], color='skyblue')
axs[2, 1].set_title("Returns Distribution")
axs[2, 1].set_xlabel("Returns")
axs[2, 1].set_ylabel("Frequency")
axs[2, 1].grid(True)

plt.show()