#!/bin/bash
echo "=========================================="
echo "Testing Portfolio Management Scenarios"
echo "=========================================="
echo ""

# Test 1: Default ($100)
echo "Test 1: Default $100 capital..."
python3 avbvd_trading_strategy.py 2>&1 | grep -A 5 "PORTFOLIO PERFORMANCE"
echo ""

# Test 2: Quick parameter check
echo "Test 2: Verifying position sizing options are available..."
grep -A 3 "POSITION_SIZE_METHOD" avbvd_trading_strategy.py | head -4
echo ""

# Test 3: Output files check
echo "Test 3: Checking enhanced output files..."
if [ -f "output/trades_2024.csv" ]; then
    echo "✓ CSV file exists"
    echo "  Columns: $(head -1 output/trades_2024.csv | tr ',' '\n' | wc -l) columns"
    echo "  First 3 columns: $(head -1 output/trades_2024.csv | cut -d',' -f1-3)"
fi

if [ -f "output/trades_2024.xlsx" ]; then
    echo "✓ Excel file exists"
    python3 -c "import pandas as pd; print('  Sheets:', ', '.join(pd.ExcelFile('output/trades_2024.xlsx').sheet_names))"
fi

echo ""
echo "=========================================="
echo "All portfolio management tests complete!"
echo "=========================================="
