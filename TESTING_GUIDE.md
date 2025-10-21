Prompt: Provide a .md file to teach me how to test this project

# Testing Guide - AVBVD Trading Strategy

## Table of Contents
1. [Initial Setup Testing](#initial-setup-testing)
2. [Basic Functionality Tests](#basic-functionality-tests)
3. [Parameter Tuning Tests](#parameter-tuning-tests)
4. [Output Verification Tests](#output-verification-tests)
5. [Performance Testing](#performance-testing)
6. [Troubleshooting Common Issues](#troubleshooting-common-issues)
7. [Advanced Testing Scenarios](#advanced-testing-scenarios)

---

## Initial Setup Testing

### Test 1: Verify Environment
**Purpose**: Ensure Python and pip are installed correctly

```bash
# Check Python version (should be 3.7 or higher)
python3 --version

# Expected output: Python 3.7.x or higher
```

**✅ Pass Criteria**: Version displays as Python 3.7.0 or higher
**❌ Fail Action**: Install Python from python.org

---

### Test 2: Verify Project Files
**Purpose**: Ensure all files are present

```bash
# List all main project files
ls -la

# You should see:
# - avbvd_trading_strategy.py
# - requirements.txt
# - README.md
# - QUICKSTART.md
# - PROJECT_SUMMARY.md
# - TESTING_GUIDE.md
# - parameter_presets.py
# - stocks/ (directory)
```

**✅ Pass Criteria**: All files listed above are present
**❌ Fail Action**: Re-download missing files

---

### Test 3: Verify Stock Data
**Purpose**: Ensure stock CSV files are available

```bash
# Check stock data directory
ls stocks/ | wc -l

# Expected output: 503 (or similar number of CSV files)

# View structure of one file
head -5 stocks/AAPL.csv

# Expected output format:
# Date,Close,Adj Close,High,Low,Open,Volume,Ticker
# 2000-01-03,3.745536,3.745536,4.017857,3.631696,...
```

**✅ Pass Criteria**:
- Stocks directory exists with CSV files
- Files have correct columns: Date, Open, High, Low, Close, Volume, Ticker

**❌ Fail Action**: Ensure stock CSV files are in the `stocks/` directory

---

### Test 4: Install Dependencies
**Purpose**: Install all required Python packages

```bash
# Install packages
pip3 install -r requirements.txt

# Verify installation
pip3 list | grep -E 'pandas|numpy|matplotlib|openpyxl'

# Expected output:
# matplotlib    3.9.4
# numpy         2.0.2
# openpyxl      3.1.5
# pandas        2.3.3
```

**✅ Pass Criteria**: All 4 packages show as installed
**❌ Fail Action**:
```bash
# Manual installation
pip3 install pandas numpy matplotlib openpyxl
```

---

## Basic Functionality Tests

### Test 5: First Run (Smoke Test)
**Purpose**: Verify the strategy runs without errors

```bash
# Run the strategy
python3 avbvd_trading_strategy.py
```

**Expected Console Output**:
```
================================================================================
ADAPTIVE VOLATILITY BREAKOUT WITH VOLUME DIVERGENCE (AVBVD)
Stock Trading Strategy Backtest
================================================================================

Backtesting Year: 2024
Strategy Parameters:
  - Volatility Lookback: 20 days
  - Volatility Threshold: 1.8x
  ...

Processing 503 stocks...
  Processed 50/503 stocks...
  Processed 100/503 stocks...
  ...

Total Trades Generated: [some number]

Performance Summary:
  - Win Rate: [percentage]%
  - Average Profit per Trade: [percentage]%
  ...

================================================================================
BACKTEST COMPLETE!
================================================================================
```

**✅ Pass Criteria**:
- Script runs to completion
- No error messages
- Output shows trades generated
- Win rate and performance metrics displayed

**❌ Fail Action**: See [Troubleshooting Common Issues](#troubleshooting-common-issues)

**Expected Runtime**: 30-60 seconds on most machines

---

### Test 6: Verify Output Files Created
**Purpose**: Ensure all output files are generated

```bash
# Check output directory structure
ls -lR output/

# Expected structure:
# output/
# ├── trades_2024.csv
# ├── trades_2024.xlsx
# └── charts/
#     ├── [ticker]_profit_[%].png (20 files)
```

**Test Commands**:
```bash
# Count number of output files
ls output/*.csv | wc -l    # Expected: 1
ls output/*.xlsx | wc -l   # Expected: 1
ls output/charts/*.png | wc -l  # Expected: 20
```

**✅ Pass Criteria**:
- CSV file exists
- Excel file exists
- Charts directory contains 20 PNG files

**❌ Fail Action**: Check console for error messages during chart generation

---

### Test 7: CSV File Structure Validation
**Purpose**: Verify CSV has correct columns and data format

```bash
# View first few lines of CSV
head -10 output/trades_2024.csv

# Expected columns:
# Ticker,Buy Date,Buy Price,Sell Date,Sell Price,Percentage Profit,Exit Reason
```

**Manual Verification**:
1. Open `output/trades_2024.csv` in Excel or text editor
2. Check columns match: Ticker, Buy Date, Buy Price, Sell Date, Sell Price, Percentage Profit, Exit Reason
3. Verify dates are in YYYY-MM-DD format
4. Verify prices are numeric (decimals)
5. Verify Percentage Profit is calculated: ((Sell Price - Buy Price) / Buy Price) × 100

**✅ Pass Criteria**:
- All 7 columns present
- Data types correct
- No missing values in critical columns

---

### Test 8: Excel File Validation
**Purpose**: Verify Excel file has multiple sheets with correct data

**Test Steps**:
1. Open `output/trades_2024.xlsx` in Excel or LibreOffice
2. Check for two sheets: "Trades" and "Summary"
3. **Trades sheet**: Should match CSV data
4. **Summary sheet**: Should contain:
   - Total Trades
   - Winning Trades
   - Losing Trades
   - Win Rate (%)
   - Average Profit (%)
   - Total Return (%)
   - Best Trade (%)
   - Worst Trade (%)

**✅ Pass Criteria**:
- Two sheets present
- Summary metrics calculated correctly
- Data matches CSV file

---

### Test 9: Chart Visualization Validation
**Purpose**: Verify charts are readable and contain all components

**Test Steps**:
1. Open any chart from `output/charts/` directory
2. Verify the chart contains 4 panels:
   - **Panel 1**: Price with volatility channels (gray shaded area)
   - **Panel 2**: Volume bars (blue) with volume velocity line (orange)
   - **Panel 3**: Gap momentum (purple line with thresholds)
   - **Panel 4**: Range efficiency (teal and dark blue lines)
3. Check for buy signals (green triangles ▲)
4. Check for sell signals (red triangles ▼)
5. Verify green/red dashed vertical lines mark the specific trade
6. Check title shows ticker and profit percentage

**✅ Pass Criteria**:
- All 4 panels visible
- Buy/sell markers clearly visible
- Title and labels present
- No rendering errors

**Example**: Open `output/charts/GL_profit_19.8pct.png`

---

## Parameter Tuning Tests

### Test 10: Change Backtest Year
**Purpose**: Verify strategy works with different years

**Test Steps**:
1. Open `avbvd_trading_strategy.py` in a text editor
2. Find line 88: `BACKTEST_YEAR = 2024`
3. Change to: `BACKTEST_YEAR = 2023`
4. Save and run: `python3 avbvd_trading_strategy.py`
5. Check output files are now named `trades_2023.csv` and `trades_2023.xlsx`

**Verify**:
```bash
# Check new files created
ls output/trades_2023.*
```

**✅ Pass Criteria**:
- Script runs successfully
- New files created with 2023 in filename
- Trades are from 2023 dates only

**Test Years**: Try 2023, 2022, 2021, 2020

---

### Test 11: Adjust Trade Count (Conservative Settings)
**Purpose**: Test parameter adjustments reduce trade count

**Test Steps**:
1. Open `avbvd_trading_strategy.py`
2. Change these parameters (around lines 92-106):
   ```python
   VOLATILITY_THRESHOLD = 2.0        # From 1.8
   VOLUME_DIVERGENCE_THRESHOLD = 0.30  # From 0.25
   EFFICIENCY_THRESHOLD = 0.70       # From 0.65
   ```
3. Save and run: `python3 avbvd_trading_strategy.py`
4. Note the "Total Trades Generated" number

**✅ Pass Criteria**:
- Trade count is LOWER than default run
- Strategy still generates some trades (not zero)
- Expected range: 50-80 trades

---

### Test 12: Adjust Trade Count (Aggressive Settings)
**Purpose**: Test parameter adjustments increase trade count

**Test Steps**:
1. Open `avbvd_trading_strategy.py`
2. Change these parameters:
   ```python
   VOLATILITY_THRESHOLD = 1.5        # From 1.8
   VOLUME_DIVERGENCE_THRESHOLD = 0.20  # From 0.25
   EFFICIENCY_THRESHOLD = 0.60       # From 0.65
   ```
3. Save and run: `python3 avbvd_trading_strategy.py`

**✅ Pass Criteria**:
- Trade count is HIGHER than default run
- Expected range: 150-250 trades

---

### Test 13: Use Parameter Presets
**Purpose**: Verify preset configurations work correctly

**Test Steps**:
1. View available presets:
   ```bash
   python3 parameter_presets.py
   ```
2. Open `parameter_presets.py` and copy the CONSERVATIVE preset
3. Paste values into `avbvd_trading_strategy.py` (lines 88-119)
4. Run: `python3 avbvd_trading_strategy.py`
5. Compare trade count to preset's target range

**Presets to Test**:
- ULTRA_CONSERVATIVE → Expected: ~20-40 trades
- CONSERVATIVE → Expected: ~40-60 trades
- MODERATE → Expected: ~80-120 trades
- AGGRESSIVE → Expected: ~150-250 trades

**✅ Pass Criteria**: Trade count falls within expected range (±20%)

---

## Output Verification Tests

### Test 14: Verify Percentage Profit Calculation
**Purpose**: Ensure profit calculations are correct

**Test Steps**:
1. Open `output/trades_2024.csv`
2. Pick any row and manually calculate:
   ```
   Percentage Profit = ((Sell Price - Buy Price) / Buy Price) × 100
   ```
3. Compare with the Percentage Profit column

**Example**:
```
Buy Price: 100.00
Sell Price: 115.00
Expected: ((115 - 100) / 100) × 100 = 15.00%
```

**✅ Pass Criteria**:
- Manual calculation matches CSV value (within 0.01%)
- Test at least 3 different trades

---

### Test 15: Verify Trade Dates Are Within Backtest Year
**Purpose**: Ensure all trades are from the specified year

**Test Steps**:
```bash
# Extract all Buy Dates and check years
cut -d',' -f2 output/trades_2024.csv | tail -n +2 | cut -d'-' -f1 | sort | uniq

# Expected output: 2024 (only)
```

**Manual Check**:
1. Open `output/trades_2024.csv`
2. Scroll through Buy Date and Sell Date columns
3. Verify all dates are in 2024

**✅ Pass Criteria**: All dates are from the backtest year only

---

### Test 16: Verify Exit Reasons Are Valid
**Purpose**: Check that all exit reasons are from expected set

**Test Steps**:
```bash
# List all unique exit reasons
cut -d',' -f7 output/trades_2024.csv | tail -n +2 | sort | uniq

# Expected output (one or more of these):
# Sell Signal
# Stop Loss
# Take Profit
# Max Hold
# Year End
```

**✅ Pass Criteria**:
- All exit reasons are from the expected list
- No blank or invalid exit reasons

---

### Test 17: Verify Win Rate Calculation
**Purpose**: Ensure win rate metric is calculated correctly

**Test Steps**:
1. Open `output/trades_2024.xlsx` → Summary sheet
2. Note the Win Rate percentage
3. Manually verify:
   ```bash
   # Count winning trades (Percentage Profit > 0)
   awk -F',' '$6 > 0 {count++} END {print count}' output/trades_2024.csv

   # Count total trades
   wc -l output/trades_2024.csv
   # Subtract 1 for header row

   # Calculate: (Winning Trades / Total Trades) × 100
   ```

**✅ Pass Criteria**:
- Win Rate in Summary sheet matches manual calculation (±0.5%)

---

## Performance Testing

### Test 18: Runtime Performance
**Purpose**: Ensure strategy runs in reasonable time

**Test Steps**:
```bash
# Time the execution
time python3 avbvd_trading_strategy.py
```

**✅ Pass Criteria**:
- Completes in under 2 minutes on modern hardware
- No hanging or freezing

**Benchmarks**:
- Fast: < 30 seconds
- Normal: 30-60 seconds
- Acceptable: 60-120 seconds
- Slow: > 120 seconds (may indicate issues)

---

### Test 19: Memory Usage
**Purpose**: Verify reasonable memory consumption

**Test Steps** (macOS/Linux):
```bash
# Monitor memory while running
/usr/bin/time -l python3 avbvd_trading_strategy.py

# Look for "maximum resident set size" in output
```

**✅ Pass Criteria**:
- Peak memory usage < 2 GB
- No memory errors

---

### Test 20: Processing All Stocks
**Purpose**: Ensure all stock files are processed

**Test Steps**:
1. Count stock files:
   ```bash
   ls stocks/*.csv | wc -l
   ```
2. Run strategy and check console output:
   ```
   Found [X] stock data files
   Processed [Y] stocks successfully
   ```
3. Compare X and Y

**✅ Pass Criteria**:
- Y is close to X (within 5%)
- Any skipped stocks should be noted in console

---

## Troubleshooting Common Issues

### Issue 1: "ModuleNotFoundError: No module named 'pandas'"

**Solution**:
```bash
pip3 install pandas numpy matplotlib openpyxl
```

---

### Issue 2: "FileNotFoundError: Stocks folder not found"

**Solution**:
```bash
# Check if stocks directory exists
ls stocks/

# If not, create it and add CSV files
mkdir stocks
# Copy your CSV files into stocks/
```

---

### Issue 3: "No trades were generated"

**Cause**: Parameters too restrictive

**Solution**:
1. Try AGGRESSIVE preset from `parameter_presets.py`
2. Or manually decrease thresholds:
   ```python
   VOLATILITY_THRESHOLD = 1.3
   VOLUME_DIVERGENCE_THRESHOLD = 0.15
   EFFICIENCY_THRESHOLD = 0.55
   ```

---

### Issue 4: Charts not generating

**Check**:
```bash
# Verify matplotlib is installed
pip3 list | grep matplotlib

# If missing:
pip3 install matplotlib
```

**macOS-specific**:
```bash
# May need to install tkinter
brew install python-tk
```

---

### Issue 5: Excel file not created

**Check**:
```bash
# Verify openpyxl is installed
pip3 list | grep openpyxl

# If missing:
pip3 install openpyxl
```

---

### Issue 6: "PermissionError" when writing files

**Solution**:
```bash
# Check permissions on output directory
ls -ld output/

# If needed, create with correct permissions
mkdir -p output/charts
chmod 755 output output/charts
```

---

## Advanced Testing Scenarios

### Test 21: Test with Limited Stock Data
**Purpose**: Verify strategy handles small datasets

**Test Steps**:
1. Create a test directory:
   ```bash
   mkdir stocks_test
   cp stocks/AAPL.csv stocks/MSFT.csv stocks/GOOGL.csv stocks_test/
   ```
2. Modify line in `avbvd_trading_strategy.py`:
   ```python
   stocks_folder = Path('stocks_test')  # Changed from 'stocks'
   ```
3. Run and verify it processes only 3 stocks

**✅ Pass Criteria**: Runs successfully with fewer stocks

---

### Test 22: Test Multiple Years in Sequence
**Purpose**: Verify consistent behavior across years

**Test Steps**:
```bash
# Create a test script
cat > test_multiple_years.sh << 'EOF'
#!/bin/bash
for year in 2021 2022 2023 2024; do
    echo "Testing year $year..."
    sed -i.bak "s/BACKTEST_YEAR = [0-9]*/BACKTEST_YEAR = $year/" avbvd_trading_strategy.py
    python3 avbvd_trading_strategy.py > "output_$year.log" 2>&1
    echo "Year $year complete"
done
EOF

chmod +x test_multiple_years.sh
./test_multiple_years.sh
```

**✅ Pass Criteria**:
- All years process successfully
- Output files created for each year

---

### Test 23: Validate Indicator Calculations
**Purpose**: Spot-check indicator calculations are correct

**Test Steps**:
1. Add debug output to `avbvd_trading_strategy.py` after line 200:
   ```python
   # Debug: Save indicators for AAPL
   if self.ticker == 'AAPL':
       self.df.to_csv('debug_AAPL_indicators.csv', index=False)
   ```
2. Run strategy
3. Open `debug_AAPL_indicators.csv`
4. Manually verify calculations for a few rows:
   - True Range = max(High-Low, |High-PrevClose|, |Low-PrevClose|)
   - ATR = rolling average of True Range
   - Gap Percent = (Open - PrevClose) / PrevClose

**✅ Pass Criteria**: Manual calculations match CSV values

---

### Test 24: Stress Test - All Parameters at Extremes
**Purpose**: Verify stability with extreme settings

**Test A - Ultra Conservative**:
```python
VOLATILITY_THRESHOLD = 3.0
VOLUME_DIVERGENCE_THRESHOLD = 0.50
EFFICIENCY_THRESHOLD = 0.90
REQUIRE_ALL_SIGNALS = True
```

**Expected**: Very few or zero trades, but no errors

**Test B - Ultra Aggressive**:
```python
VOLATILITY_THRESHOLD = 1.1
VOLUME_DIVERGENCE_THRESHOLD = 0.05
EFFICIENCY_THRESHOLD = 0.40
REQUIRE_ALL_SIGNALS = False
```

**Expected**: Very many trades (300+), but no errors

**✅ Pass Criteria**: Script completes without errors in both cases

---

## Test Results Checklist

Use this checklist to track your testing progress:

### Setup Tests
- [ ] Test 1: Python version verified (3.7+)
- [ ] Test 2: All project files present
- [ ] Test 3: Stock data directory exists with CSV files
- [ ] Test 4: Dependencies installed successfully

### Functionality Tests
- [ ] Test 5: First run completes without errors
- [ ] Test 6: Output files created (CSV, Excel, charts)
- [ ] Test 7: CSV structure is correct
- [ ] Test 8: Excel has Trades and Summary sheets
- [ ] Test 9: Charts render correctly with all panels

### Parameter Tests
- [ ] Test 10: Different years work (2023, 2022, 2021)
- [ ] Test 11: Conservative settings reduce trades
- [ ] Test 12: Aggressive settings increase trades
- [ ] Test 13: Parameter presets work as expected

### Verification Tests
- [ ] Test 14: Profit calculations are accurate
- [ ] Test 15: Trade dates within backtest year
- [ ] Test 16: Exit reasons are valid
- [ ] Test 17: Win rate calculation correct

### Performance Tests
- [ ] Test 18: Runtime under 2 minutes
- [ ] Test 19: Memory usage reasonable
- [ ] Test 20: All stocks processed

### Advanced Tests (Optional)
- [ ] Test 21: Works with limited stock data
- [ ] Test 22: Multiple years in sequence
- [ ] Test 23: Indicator calculations verified
- [ ] Test 24: Extreme parameters handled

---

## Final Validation

After completing all tests, verify:

1. **Functionality**: ✅ Strategy runs end-to-end without errors
2. **Output Quality**: ✅ CSV, Excel, and charts are professional quality
3. **Accuracy**: ✅ Calculations are correct
4. **Performance**: ✅ Runs in reasonable time
5. **Flexibility**: ✅ Parameters can be adjusted for different results

---

## Quick Test Summary

For a rapid validation, run these 5 essential tests:

```bash
# 1. Environment check
python3 --version && pip3 list | grep -E 'pandas|numpy|matplotlib|openpyxl'

# 2. Quick run
python3 avbvd_trading_strategy.py

# 3. Check outputs
ls -lh output/*.csv output/*.xlsx && ls output/charts/*.png | wc -l

# 4. View first trades
head -10 output/trades_2024.csv

# 5. Parameter test - change year and run again
sed -i.bak 's/BACKTEST_YEAR = 2024/BACKTEST_YEAR = 2023/' avbvd_trading_strategy.py
python3 avbvd_trading_strategy.py
```

**If all 5 pass**: ✅ Project is working correctly!

---

## Getting Help

If tests fail:
1. Check [Troubleshooting Common Issues](#troubleshooting-common-issues) section
2. Review console error messages carefully
3. Verify all dependencies are installed: `pip3 list`
4. Check file permissions: `ls -la`
5. Ensure stock CSV files have correct format

For detailed documentation, see:
- [README.md](README.md) - Full project documentation
- [QUICKSTART.md](QUICKSTART.md) - Getting started guide
- [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Assessment overview

---

**Happy Testing!** 🧪✅
