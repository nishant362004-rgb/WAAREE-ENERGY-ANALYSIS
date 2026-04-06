# 📈 Waaree Energies Stock Analysis

A Python-based technical analysis project for **Waaree Energies Ltd (WAAREEENER.NS)** — one of India's leading solar energy companies. This project fetches historical stock data and generates visual insights using key financial indicators.

---

## 📊 Features

- **5-Year Price Trend** — Closing price over time
- **Monthly High-Low Pattern** — Monthly price range visualization
- **Monthly Trading Volume** — Bar chart of cumulative monthly volume
- **MACD Indicator** — Momentum analysis using EMA crossovers
- **Support & Resistance Levels** — Historical price floor and ceiling
- **Returns Distribution** — Histogram of daily percentage returns

---

## 🖼️ Sample Output

![Waaree Stock Analysis](waaree_stock_analysis.png)

---

## 🛠️ Tech Stack

| Library        | Purpose                        |
|----------------|--------------------------------|
| `yfinance`     | Fetch stock data from Yahoo Finance |
| `pandas`       | Data manipulation               |
| `matplotlib`   | Plotting charts                 |
| `seaborn`      | Returns distribution histogram  |

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/waaree-stock-analysis.git
cd waaree-stock-analysis
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the analysis

```bash
python analysis.py
```

The script will fetch data from Yahoo Finance and display the 6-panel chart.

---

## 📁 Project Structure

```
waaree-stock-analysis/
│
├── analysis.py                  # Main analysis script
├── waaree_stock_analysis.png    # Sample output chart
├── requirements.txt             # Python dependencies
├── .gitignore                   # Files to exclude from Git
└── README.md                    # Project documentation
```

---

## 📌 Stock Details

- **Ticker:** `WAAREEENER.NS`
- **Exchange:** NSE (National Stock Exchange of India)
- **Sector:** Renewable Energy / Solar

---

## ⚠️ Disclaimer

This project is for **educational purposes only** and does not constitute financial advice. Always do your own research before making investment decisions.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
