"""
Parameter Presets for AVBVD Trading Strategy

This file contains pre-configured parameter sets that generate different
numbers of trades. Use these to quickly tune the strategy for your desired
trade count.

To use a preset, copy the parameters into avbvd_trading_strategy.py
"""

# ==============================================================================
# PRESET 1: CONSERVATIVE (Target: ~40-60 trades per year)
# ==============================================================================
# Very selective, requires strong signals across all components
CONSERVATIVE = {
    'BACKTEST_YEAR': 2024,
    'VOLATILITY_THRESHOLD': 2.0,           # Requires 100% volatility expansion
    'VOLUME_DIVERGENCE_THRESHOLD': 0.30,   # Strong divergence required
    'VOLUME_ACCELERATION_THRESHOLD': 0.35,
    'GAP_EXTENSION_THRESHOLD': 0.5,        # Clear gap patterns only
    'POSITIVE_GAP_THRESHOLD': 0.015,       # 1.5% gap minimum
    'EFFICIENCY_THRESHOLD': 0.70,          # High efficiency required
    'MIN_HOLDING_PERIOD': 7,               # Longer holds
    'POSITION_CHANNEL_THRESHOLD': 0.20,    # Only extreme positions
    'REQUIRE_VOLUME_CONFIRMATION': True,
    'REQUIRE_GAP_CONFIRMATION': True,
    'REQUIRE_EFFICIENCY_CONFIRMATION': True,
    'REQUIRE_ALL_SIGNALS': False,          # 3 of 5 minimum
}

# ==============================================================================
# PRESET 2: MODERATE (Target: ~80-120 trades per year) - CURRENT DEFAULT
# ==============================================================================
# Balanced approach with good signal quality
MODERATE = {
    'BACKTEST_YEAR': 2024,
    'VOLATILITY_THRESHOLD': 1.8,           # 80% expansion
    'VOLUME_DIVERGENCE_THRESHOLD': 0.25,   # Moderate divergence
    'VOLUME_ACCELERATION_THRESHOLD': 0.30,
    'GAP_EXTENSION_THRESHOLD': 0.4,        # Moderate gap patterns
    'POSITIVE_GAP_THRESHOLD': 0.01,        # 1% gap minimum
    'EFFICIENCY_THRESHOLD': 0.65,          # Good efficiency
    'MIN_HOLDING_PERIOD': 5,               # Medium holds
    'POSITION_CHANNEL_THRESHOLD': 0.25,    # Moderate positions
    'REQUIRE_VOLUME_CONFIRMATION': True,
    'REQUIRE_GAP_CONFIRMATION': True,
    'REQUIRE_EFFICIENCY_CONFIRMATION': True,
    'REQUIRE_ALL_SIGNALS': False,          # 3 of 5 minimum
}

# ==============================================================================
# PRESET 3: AGGRESSIVE (Target: ~150-250 trades per year)
# ==============================================================================
# More trades, potentially more noise
AGGRESSIVE = {
    'BACKTEST_YEAR': 2024,
    'VOLATILITY_THRESHOLD': 1.5,           # 50% expansion
    'VOLUME_DIVERGENCE_THRESHOLD': 0.20,   # Lower threshold
    'VOLUME_ACCELERATION_THRESHOLD': 0.25,
    'GAP_EXTENSION_THRESHOLD': 0.3,        # Looser gap criteria
    'POSITIVE_GAP_THRESHOLD': 0.005,       # 0.5% gap minimum
    'EFFICIENCY_THRESHOLD': 0.60,          # Lower efficiency OK
    'MIN_HOLDING_PERIOD': 3,               # Shorter holds
    'POSITION_CHANNEL_THRESHOLD': 0.30,    # Wider entry zone
    'REQUIRE_VOLUME_CONFIRMATION': True,
    'REQUIRE_GAP_CONFIRMATION': False,     # Don't require gap
    'REQUIRE_EFFICIENCY_CONFIRMATION': False, # Don't require efficiency
    'REQUIRE_ALL_SIGNALS': False,          # 3 of 5 minimum
}

# ==============================================================================
# PRESET 4: VERY AGGRESSIVE (Target: ~300+ trades per year)
# ==============================================================================
# Maximum trades, high turnover
VERY_AGGRESSIVE = {
    'BACKTEST_YEAR': 2024,
    'VOLATILITY_THRESHOLD': 1.3,           # 30% expansion
    'VOLUME_DIVERGENCE_THRESHOLD': 0.15,   # Minimal divergence
    'VOLUME_ACCELERATION_THRESHOLD': 0.20,
    'GAP_EXTENSION_THRESHOLD': 0.2,        # Any gap pattern
    'POSITIVE_GAP_THRESHOLD': 0.003,       # 0.3% gap minimum
    'EFFICIENCY_THRESHOLD': 0.55,          # Low efficiency OK
    'MIN_HOLDING_PERIOD': 2,               # Very short holds
    'POSITION_CHANNEL_THRESHOLD': 0.35,    # Wide entry zone
    'REQUIRE_VOLUME_CONFIRMATION': False,  # Optional
    'REQUIRE_GAP_CONFIRMATION': False,     # Optional
    'REQUIRE_EFFICIENCY_CONFIRMATION': False, # Optional
    'REQUIRE_ALL_SIGNALS': False,          # 3 of 5 minimum
}

# ==============================================================================
# PRESET 5: ULTRA CONSERVATIVE (Target: ~20-40 trades per year)
# ==============================================================================
# Very few trades, only the highest conviction setups
ULTRA_CONSERVATIVE = {
    'BACKTEST_YEAR': 2024,
    'VOLATILITY_THRESHOLD': 2.2,           # Major volatility spike
    'VOLUME_DIVERGENCE_THRESHOLD': 0.35,   # Very strong divergence
    'VOLUME_ACCELERATION_THRESHOLD': 0.40,
    'GAP_EXTENSION_THRESHOLD': 0.6,        # Very clear patterns
    'POSITIVE_GAP_THRESHOLD': 0.02,        # 2% gap minimum
    'EFFICIENCY_THRESHOLD': 0.75,          # Very high efficiency
    'MIN_HOLDING_PERIOD': 10,              # Long holds
    'POSITION_CHANNEL_THRESHOLD': 0.15,    # Only extreme positions
    'REQUIRE_VOLUME_CONFIRMATION': True,
    'REQUIRE_GAP_CONFIRMATION': True,
    'REQUIRE_EFFICIENCY_CONFIRMATION': True,
    'REQUIRE_ALL_SIGNALS': True,           # ALL 5 components must agree!
}

# ==============================================================================
# PRESET 6: YEAR 2023 - MODERATE
# ==============================================================================
# Same as moderate but for 2023 data
YEAR_2023_MODERATE = {
    'BACKTEST_YEAR': 2023,  # Different year
    'VOLATILITY_THRESHOLD': 1.8,
    'VOLUME_DIVERGENCE_THRESHOLD': 0.25,
    'VOLUME_ACCELERATION_THRESHOLD': 0.30,
    'GAP_EXTENSION_THRESHOLD': 0.4,
    'POSITIVE_GAP_THRESHOLD': 0.01,
    'EFFICIENCY_THRESHOLD': 0.65,
    'MIN_HOLDING_PERIOD': 5,
    'POSITION_CHANNEL_THRESHOLD': 0.25,
    'REQUIRE_VOLUME_CONFIRMATION': True,
    'REQUIRE_GAP_CONFIRMATION': True,
    'REQUIRE_EFFICIENCY_CONFIRMATION': True,
    'REQUIRE_ALL_SIGNALS': False,
}

# ==============================================================================
# HOW TO USE THESE PRESETS
# ==============================================================================
"""
To use a preset:

1. Open avbvd_trading_strategy.py

2. Find the "STRATEGY PARAMETERS" section (around line 84)

3. Replace the parameter values with values from your chosen preset

4. Run the script: python3 avbvd_trading_strategy.py

Example for CONSERVATIVE preset:
    BACKTEST_YEAR = 2024
    VOLATILITY_THRESHOLD = 2.0
    VOLUME_DIVERGENCE_THRESHOLD = 0.30
    ... (etc)

You can also mix and match parameters from different presets to fine-tune!
"""

# ==============================================================================
# PARAMETER TUNING GUIDE
# ==============================================================================
"""
EFFECT OF EACH PARAMETER:

1. VOLATILITY_THRESHOLD (1.3 to 2.2):
   - Higher = Fewer trades (only extreme volatility events)
   - Lower = More trades (catches more breakouts)
   - Most impactful parameter

2. VOLUME_DIVERGENCE_THRESHOLD (0.15 to 0.35):
   - Higher = Fewer trades (stronger divergence required)
   - Lower = More trades (any divergence accepted)
   - Second most impactful

3. EFFICIENCY_THRESHOLD (0.55 to 0.75):
   - Higher = Fewer trades (only clean trends)
   - Lower = More trades (choppy moves OK)
   - Moderate impact

4. GAP_EXTENSION_THRESHOLD (0.2 to 0.6):
   - Higher = Fewer trades (very clear gap behavior)
   - Lower = More trades (any gap pattern)
   - Moderate impact

5. POSITIVE_GAP_THRESHOLD (0.003 to 0.02):
   - Higher = Fewer trades (only large gaps)
   - Lower = More trades (small gaps count)
   - Moderate impact

6. MIN_HOLDING_PERIOD (2 to 10 days):
   - Higher = Fewer trades (longer holds, fewer entries)
   - Lower = More trades (quick turnover)
   - Lower impact on count, higher impact on returns

7. POSITION_CHANNEL_THRESHOLD (0.15 to 0.35):
   - Lower = Fewer trades (only extreme positions)
   - Higher = More trades (wider entry zone)
   - Lower impact

8. REQUIRE_ALL_SIGNALS (True/False):
   - True = Much fewer trades (all 5 components must agree)
   - False = More trades (majority vote: 3 of 5)
   - Very high impact when True

9. REQUIRE_*_CONFIRMATION (True/False):
   - Each True = Fewer trades
   - Each False = More trades
   - Moderate impact per parameter

TUNING STRATEGY:

To get exactly 50 trades:
1. Start with MODERATE preset (currently gives ~113 trades)
2. Increase VOLATILITY_THRESHOLD to 1.9 or 2.0
3. Increase VOLUME_DIVERGENCE_THRESHOLD to 0.28-0.30
4. Test and adjust further if needed

To get exactly 100 trades:
1. Start with MODERATE preset (currently gives ~113 trades)
2. Slightly increase VOLATILITY_THRESHOLD to 1.85
3. Or increase EFFICIENCY_THRESHOLD to 0.67
4. Small adjustments = fine tuning
"""

if __name__ == "__main__":
    print("=" * 80)
    print("AVBVD STRATEGY PARAMETER PRESETS")
    print("=" * 80)
    print("\nAvailable presets:")
    print("  1. ULTRA_CONSERVATIVE  - Target: ~20-40 trades/year")
    print("  2. CONSERVATIVE        - Target: ~40-60 trades/year")
    print("  3. MODERATE (DEFAULT)  - Target: ~80-120 trades/year (Current: 113)")
    print("  4. AGGRESSIVE          - Target: ~150-250 trades/year")
    print("  5. VERY_AGGRESSIVE     - Target: ~300+ trades/year")
    print("  6. YEAR_2023_MODERATE  - 2023 backtest with moderate settings")
    print("\nTo use a preset, copy the parameters into avbvd_trading_strategy.py")
    print("\nCurrent MODERATE preset parameters:")
    print("-" * 80)
    for key, value in MODERATE.items():
        print(f"  {key} = {value}")
    print("=" * 80)
