# Quick Start Guide - AVBVD Trading Strategy

## Getting Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Strategy
```bash
python3 avbvd_trading_strategy.py
```

### Step 3: View Results
- **Trades CSV**: `output/trades_2024.csv`
- **Trades Excel**: `output/trades_2024.xlsx`
- **Charts**: `output/charts/` directory

## Changing the Year

Edit line 88 in `avbvd_trading_strategy.py`:
```python
BACKTEST_YEAR = 2023  # Change from 2024 to any year
```

## Adjusting Number of Trades

The current configuration generates **113 trades** for 2024.

### To get ~50 trades:
Edit these lines in `avbvd_trading_strategy.py` (around line 92-106):
```python
VOLATILITY_THRESHOLD = 2.0        # Increase from 1.8
VOLUME_DIVERGENCE_THRESHOLD = 0.30  # Increase from 0.25
EFFICIENCY_THRESHOLD = 0.70       # Increase from 0.65
```

### To get more trades (~150-200):
```python
VOLATILITY_THRESHOLD = 1.5        # Decrease from 1.8
VOLUME_DIVERGENCE_THRESHOLD = 0.20  # Decrease from 0.25
EFFICIENCY_THRESHOLD = 0.60       # Decrease from 0.65
```

### Or use presets:
1. View available presets: `python3 parameter_presets.py`
2. Copy desired preset parameters into `avbvd_trading_strategy.py`
3. Run the strategy again

## Understanding the Output

### Trades Spreadsheet Columns:
- **Ticker**: Stock symbol (e.g., AAPL, MSFT)
- **Buy Date**: When the buy signal occurred
- **Buy Price**: Price at purchase
- **Sell Date**: When the position was closed
- **Sell Price**: Price at exit
- **Percentage Profit**: (Sell - Buy) / Buy × 100
- **Exit Reason**: Why trade was closed (Sell Signal, Stop Loss, Take Profit, Max Hold, Year End)

### Chart Components:
1. **Top Panel**: Price with volatility channels and buy/sell markers
2. **Second Panel**: Volume bars and volume velocity
3. **Third Panel**: Gap momentum indicator
4. **Fourth Panel**: Range efficiency indicator

## Key Parameters Explained

| Parameter | Default | Effect | To Get Fewer Trades |
|-----------|---------|--------|-------------------|
| VOLATILITY_THRESHOLD | 1.8 | How much volatility expansion required | Increase to 2.0+ |
| VOLUME_DIVERGENCE_THRESHOLD | 0.25 | How strong volume divergence must be | Increase to 0.30+ |
| EFFICIENCY_THRESHOLD | 0.65 | How efficient price moves must be | Increase to 0.70+ |
| MIN_HOLDING_PERIOD | 5 | Minimum days to hold | Increase to 7+ |
| STOP_LOSS_PERCENT | -0.08 | -8% loss triggers exit | Decrease (tighter stop) |
| TAKE_PROFIT_PERCENT | 0.15 | 15% gain triggers exit | Decrease (faster profits) |

## Example Workflow

### For exactly ~50 trades:
1. Edit `avbvd_trading_strategy.py`
2. Change line 92: `VOLATILITY_THRESHOLD = 2.0`
3. Change line 97: `VOLUME_DIVERGENCE_THRESHOLD = 0.28`
4. Change line 106: `EFFICIENCY_THRESHOLD = 0.68`
5. Save and run: `python3 avbvd_trading_strategy.py`
6. Check trade count in console output
7. Fine-tune if needed

## Common Issues

### "No module named 'pandas'"
**Solution**: Run `pip install -r requirements.txt` or `pip3 install -r requirements.txt`

### "Stocks folder not found"
**Solution**: Ensure CSV files are in a `stocks/` directory in the same folder as the script

### "No trades generated"
**Solution**: Parameters too restrictive. Try the AGGRESSIVE preset from `parameter_presets.py`

### Charts not generating
**Solution**: Check that `matplotlib` is installed. Some environments may need: `pip install matplotlib --upgrade`

## Performance Summary (Current Settings)

With default MODERATE parameters:
- **Total Trades**: 113
- **Win Rate**: 53.10%
- **Average Profit**: 0.39% per trade
- **Total Return**: 44.49%
- **Best Trade**: +19.82%
- **Worst Trade**: -14.03%

## Tips for Best Results

1. **Start with defaults**: Run once to see baseline results
2. **Tune gradually**: Change one parameter at a time
3. **Check win rate**: If below 50%, parameters may be too loose
4. **Review charts**: Top trades show what's working
5. **Test multiple years**: Try 2023, 2022, 2021 to see consistency

## File Structure
```
.
├── avbvd_trading_strategy.py    # Main strategy (RUN THIS)
├── parameter_presets.py          # Pre-configured settings
├── requirements.txt              # Dependencies
├── README.md                     # Full documentation
├── QUICKSTART.md                 # This file
├── PROJECT_SUMMARY.md            # Assessment checklist
├── stocks/                       # Stock data (503 CSV files)
└── output/                       # Generated results
    ├── trades_2024.csv
    ├── trades_2024.xlsx
    └── charts/                   # 20 PNG charts
```

## Next Steps

1. ✅ Run the default strategy
2. ✅ Review the Excel file and charts
3. ✅ Adjust parameters for desired trade count
4. ✅ Try different years (2023, 2022, 2021)
5. ✅ Experiment with parameter presets
6. ✅ Analyze which indicators drive profitability

## Support

For detailed strategy explanation, see [README.md](README.md)
For assessment requirements, see [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)
For parameter tuning, see [parameter_presets.py](parameter_presets.py)

---

**Remember**: This is for educational purposes only. Do not use for actual trading.
