# Adaptive Volatility Breakout with Volume Divergence (AVBVD) Trading Strategy

## Project Overview

This is a Python-based stock trading backtesting system that implements the **Adaptive Volatility Breakout with Volume Divergence (AVBVD)** strategy. This project demonstrates Level 3 Programming, where code is generated entirely through AI prompts written in English.

**DISCLAIMER**: This is an educational project only. DO NOT use this for actual trading or investment decisions. Even the best quantitative hedge funds struggle to consistently beat the market, and this strategy is for learning purposes only.

## Strategy Description

The AVBVD strategy combines four unique, non-obvious technical indicators to generate buy and sell signals:

### 1. Dynamic Volatility Channels (30% - Additional Strategy)
Instead of using simple Bollinger Bands, this component:
- Calculates True Range Expansion Zones
- Uses the ratio of (High-Low) to rolling average true range (ATR)
- Identifies when daily volatility expands beyond historical norms
- Normalizes by each ticker's own volatility history (not market-wide)
- Creates adaptive channels that respond to changing market conditions

### 2. Volume-Price Momentum Divergence (30% - Additional Strategy)
This component captures "smart money" behavior:
- Calculates Volume Velocity (rate of change in volume)
- Compares price momentum vs volume momentum
- **Buy Signal**: When price is flat/declining BUT volume is accelerating (accumulation)
- **Sell Signal**: When price is rising BUT volume is declining (distribution)
- Identifies institutional money flows before price movements

### 3. Gap Sentiment Analysis (30% - Unique Feature)
This innovative component analyzes overnight gaps:
- Measures overnight gaps: (Open - Previous Close) / Previous Close
- Creates a Gap Momentum Score using weighted average of recent gaps
- Tracks whether gaps get "filled" or "extended" during the trading day
- Calculates Gap Fill Ratio: (Close - Open) / (Open - Previous Close)
- Identifies continuation vs reversal patterns based on gap behavior

### 4. Intraday Range Efficiency (30% - Unique Feature)
This component measures the quality of price movements:
- Calculates Directional Movement Ratio: (Close - Open) / (High - Low)
- High ratio = efficient trending day (close near high or low)
- Low ratio = indecisive, choppy day
- Uses multi-day patterns of efficiency to predict breakouts
- Identifies when momentum is building vs weakening

### Combined Signal Logic

**BUY SIGNALS** are generated when at least 3 of 5 conditions are met:
1. True Range expansion > threshold (volatility breakout beginning)
2. Volume velocity increasing while price stable/down (accumulation)
3. Positive gap momentum with gap extension (bullish continuation)
4. Recent days showing increasing directional efficiency (trend forming)
5. Current price in lower portion of volatility channel (good entry)

**SELL SIGNALS** are generated when at least 3 of 5 conditions are met:
1. True Range contraction (volatility exhaustion)
2. Volume velocity declining while price up (distribution)
3. Negative gap momentum or gaps getting filled (reversal)
4. Directional efficiency declining (loss of trend strength)
5. Price in upper portion of volatility channel (take profit zone)

## Project Features

### Core Features (40%)
✅ **Spreadsheet Generation**: Creates CSV and Excel files with trade history including:
- Ticker symbol
- Buy Date and Buy Price
- Sell Date and Sell Price
- Percentage Profit
- Exit Reason (Sell Signal, Take Profit, Stop Loss, Max Hold, Year End)

✅ **Chart Visualization**: Generates comprehensive multi-panel charts showing:
- Price action with volatility channels
- Buy signals (green triangles) and sell signals (red triangles)
- Volume bars with volume velocity overlay
- Gap momentum indicator
- Range efficiency indicator
- All with proper legends and labels

✅ **Configurable Parameters**: All strategy parameters stored in easily adjustable variables:
- `BACKTEST_YEAR`: Change the year being analyzed
- Volatility parameters (lookback, threshold, channel width)
- Volume parameters (velocity period, divergence threshold)
- Gap parameters (momentum window, extension threshold)
- Efficiency parameters (threshold, window)
- Risk management (stop loss, take profit, holding periods)

### Additional Strategies (30%)
✅ **Dynamic Volatility Analysis**: Uses True Range normalization instead of standard Bollinger Bands
✅ **Volume Divergence Detection**: Captures institutional accumulation/distribution patterns
✅ **Multi-factor Confirmation**: Requires multiple independent signals to confirm trades
✅ **Adaptive Risk Management**: Stop loss and take profit based on volatility conditions

### Unique Features (30%)
✅ **Gap Sentiment Analysis**: Novel approach to analyzing overnight gaps and intraday follow-through
✅ **Range Efficiency Metric**: Original indicator measuring directional movement quality
✅ **Ticker-Specific Normalization**: All indicators adapt to individual stock characteristics
✅ **Exit Reason Tracking**: Detailed categorization of why each trade was closed
✅ **Performance Analytics**: Win rate, average profit, total return calculations

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Clone or download this project to your local machine

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

Required packages:
- pandas >= 2.0.0
- numpy >= 1.24.0
- matplotlib >= 3.7.0
- openpyxl >= 3.1.0

3. Ensure your stock data CSV files are in a folder named `stocks/` in the project directory

## Usage

### Running the Backtest

Simply run the main script:
```bash
python avbvd_trading_strategy.py
```

or

```bash
python3 avbvd_trading_strategy.py
```

### Adjusting Parameters

To change the backtesting year or other parameters, edit the variables at the top of `avbvd_trading_strategy.py`:

```python
# Change the year being analyzed
BACKTEST_YEAR = 2024  # Change to 2023, 2022, etc.

# Adjust to get more or fewer trades
VOLATILITY_THRESHOLD = 1.8  # Increase for fewer trades, decrease for more
VOLUME_DIVERGENCE_THRESHOLD = 0.25  # Adjust sensitivity
EFFICIENCY_THRESHOLD = 0.65  # Higher = more selective

# Risk management
STOP_LOSS_PERCENT = -0.08  # -8% stop loss
TAKE_PROFIT_PERCENT = 0.15  # 15% take profit
```

### Output Files

After running the backtest, you'll find:

1. **`output/trades_2024.csv`**: CSV file with all trades
2. **`output/trades_2024.xlsx`**: Excel file with two sheets:
   - "Trades": Detailed trade history
   - "Summary": Performance metrics
3. **`output/charts/`**: Directory containing visualization charts for top trades

## Project Structure

```
.
├── avbvd_trading_strategy.py    # Main strategy implementation
├── requirements.txt              # Python dependencies
├── README.md                     # This file
├── stocks/                       # Stock data CSV files (*.csv)
│   ├── AAPL.csv
│   ├── MSFT.csv
│   └── ... (503 total files)
└── output/                       # Generated output (created on first run)
    ├── trades_2024.csv          # Trade history CSV
    ├── trades_2024.xlsx         # Trade history Excel
    └── charts/                   # Visualization charts
        ├── GL_profit_19.8pct.png
        ├── MPWR_profit_17.3pct.png
        └── ... (top 20 trades)
```

## Results (2024 Backtest)

Based on the default parameters:

- **Total Trades**: 113
- **Win Rate**: 53.10%
- **Average Profit per Trade**: 0.39%
- **Total Return**: 44.49%
- **Best Trade**: +19.82% (GL - Globe Life Inc)
- **Worst Trade**: -14.03% (MPWR - Monolithic Power Systems)

Exit Reasons Distribution:
- Sell Signal: Majority of exits
- Stop Loss: Risk management triggered
- Take Profit: 15% profit target hit
- Max Hold: 30-day maximum holding period
- Year End: Open positions at end of backtest period

## Strategy Advantages

1. **Multi-Dimensional**: Combines 4 independent components for robust signals
2. **Non-Obvious**: Avoids commonly used indicators (RSI, MACD, simple MA)
3. **Adaptive**: Normalizes to each stock's individual characteristics
4. **Risk-Managed**: Built-in stop loss and take profit mechanisms
5. **Well-Documented**: Comprehensive comments explaining all calculations

## Limitations and Considerations

1. **Survivorship Bias**: Using current S&P 500 constituents may overstate performance
2. **Transaction Costs**: Does not account for commissions, slippage, or spreads
3. **Liquidity**: Assumes unlimited liquidity for all trades
4. **Data Quality**: Results depend on accuracy of historical data
5. **Market Regime**: Strategy may perform differently in various market conditions
6. **Overfitting Risk**: Parameters tuned on historical data may not work in future

## Educational Value

This project demonstrates several advanced concepts:

- Time series analysis and technical indicator calculation
- Multi-factor signal generation and confirmation
- Backtesting methodology and performance evaluation
- Data visualization and reporting
- Python programming with pandas, numpy, and matplotlib
- Code organization and documentation best practices

## AI Prompt Engineering

This project was created using detailed English prompts to AI (Level 3 Programming). The prompts are documented at the beginning of `avbvd_trading_strategy.py` and cover:

1. Initial strategy design and implementation
2. Parameter configuration and tuning
3. Visualization requirements
4. Spreadsheet export and reporting

This demonstrates how natural language can be used as a programming language to generate complex, functional code.

## License

This project is for educational purposes only. Use at your own risk.

## Acknowledgments

- Stock data sourced from S&P 500 historical records
- Created as part of a Full Stack Development AI Assessment
- Demonstrates the power of AI-assisted programming and prompt engineering

---

**Remember**: Past performance is not indicative of future results. This strategy is for educational purposes only and should not be used for actual trading decisions.
