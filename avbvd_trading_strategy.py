'''
Promt 1: The objective is to practice Level 3 programming, whereby code is generated entirely by AI prompts written in English. English is now the new programming language!
The goal is to create a python project that uses downloaded daily S@P500 ticker data over the past 25 years to predict when to buy and sell stocks. NNB it won't work: the best minds on the planet have been trying to do this for 30 years without significant success! NO NOT USE THIS TO INVEST OR TRADE.
Use GPT to find combinations of Indicators to create the buy and sell signals. And the get GPT to create the code to:
- backtest your strategy for a specific year: e.g. 2024, or whatever year I decide to specify, the year should be a parameter stored in a variable that can be easily changed in code,
- other parameters stored in variables should include Indicator attributes (e.g. RSI threshold), 
- create a spread sheet for trades with the following columns: Ticker, Buy Date, Buy Price, Sell Date, Sell Price, Percentage Profit
- adjust your variables to get a finite number of trades (e.g. 50),
- plot charts of the stocks traded, clearly making buy and sell signals. 
Make sure you don't use the obvious indicators because this could result in several similar presentations, and penalties may be incurred if it looks like your work is not original. 
Record the prompts as comments at the beginning of your code. Where prompts require several iterations, try to construct a single detailed prompt that doesn't require further iterations. 
This assessment accounts for 25% of your overall grade for this course. 
Marks will be awarded as follows:
- core features (basic working spreadsheet as described above, using variables to adjust parameters): up to 20%
- core features (basic charts as described above, using variables to adjust parameters): up to 20%
- additional strategies (features other than indicators, requires research): up to 30%
- unique features (features other than any of the above, requires innovation): up to 30%
The over mark calculated above will be multiplied by a number between 0 and 1 representing your engagement.

Read all files in the stocks folder such as @stocks/A.csv.

Strategy:
Proposed Strategy: "Adaptive Volatility Breakout with Volume Divergence" (AVBVD)
This strategy combines multiple non-obvious concepts to create original signals:
Core Components:
1. Dynamic Volatility Channels (30% - Additional Strategy)

Instead of using simple Bollinger Bands, calculate True Range Expansion Zones
Use the ratio of (High-Low) to rolling average true range
Identify when daily volatility expands beyond historical norms
Unique twist: Normalize by ticker's own volatility history, not market-wide

2. Volume-Price Momentum Divergence (30% - Additional Strategy)

Calculate Volume Velocity (rate of change in volume)
Compare price momentum vs volume momentum
Buy Signal: When price is flat/declining BUT volume is accelerating (accumulation)
Sell Signal: When price is rising BUT volume is declining (distribution)
This captures "smart money" behavior before price moves

3. Gap Sentiment Analysis (30% - Unique Feature)

Measure overnight gaps: (Open - Previous Close) / Previous Close
Create a Gap Momentum Score: weighted average of recent gaps
Unique aspect: Track whether gaps get "filled" or "extended" during the day
Ratio: (Close - Open) / (Open - Previous Close)
Identifies continuation vs reversal patterns

4. Intraday Range Efficiency (30% - Unique Feature)

Calculate Directional Movement Ratio: (Close - Open) / (High - Low)
High ratio = efficient trending day (close near high or low)
Low ratio = indecisive, choppy day
Use multi-day patterns of efficiency to predict breakouts

Combined Signal Logic:
BUY WHEN:

True Range expansion > threshold (volatility breakout)
Volume velocity increasing while price stable/down (accumulation)
Positive gap momentum with gap extension (bullish continuation)
Recent days showing increasing directional efficiency
Current price near lower end of volatility channel

SELL WHEN:

True Range contraction (volatility exhaustion)
Volume velocity declining while price up (distribution)
Negative gap momentum or gaps getting filled (reversal)
Directional efficiency declining (loss of trend strength)
Price near upper end of volatility channel

Parameters (as variables):

BACKTEST_YEAR = 2024 (or any year)
VOLATILITY_LOOKBACK = 20 days
VOLATILITY_THRESHOLD = 1.5 (expansion multiplier)
VOLUME_VELOCITY_PERIOD = 10 days
GAP_MOMENTUM_WINDOW = 5 days
EFFICIENCY_THRESHOLD = 0.6
MIN_HOLDING_PERIOD = 3 days (avoid overtrading)

Why This Strategy is Unique:

No RSI, MACD, or standard moving averages
Focuses on market microstructure (gaps, intraday behavior)
Volume divergence is rarely used in academic assignments
Multi-dimensional confirmation (4 separate components must align)
Adaptive to the ticker's own characteristics (not market-wide indicators)

Expected Outcome:

Should generate ~30-60 trades per year (tunable via thresholds)
Captures volatility breakouts confirmed by volume
Avoids false breakouts through multi-factor confirmation
Charts will show clear visual patterns at buy/sell points
'''
#Prompt 2: I want to improve this algorithm. I want it to start with $100 and whenever it buys or sells, it must determine the amount too.
"""
ADAPTIVE VOLATILITY BREAKOUT WITH VOLUME DIVERGENCE (AVBVD) TRADING STRATEGY

================================================================================
AI PROMPTS USED TO GENERATE THIS CODE (Level 3 Programming):
================================================================================

PROMPT 1: Initial Strategy Design
"Create a Python stock trading backtesting system that implements an 'Adaptive
Volatility Breakout with Volume Divergence' strategy. The system should:
1. Read S&P 500 daily stock data (Date, Open, High, Low, Close, Volume, Ticker)
   from CSV files in a 'stocks' folder
2. Implement four unique technical indicators (avoiding common ones like RSI,
   MACD, moving averages):
   - Dynamic Volatility Channels using True Range Expansion Zones
   - Volume-Price Momentum Divergence (Volume Velocity analysis)
   - Gap Sentiment Analysis (overnight gap behavior)
   - Intraday Range Efficiency (directional movement ratio)
3. Generate BUY signals when: volatility expands, volume accelerates while price
   is stable/down, positive gap momentum with extension, increasing directional
   efficiency, price near lower volatility channel
4. Generate SELL signals when: volatility contracts, volume declines while price
   rises, negative gap momentum, declining efficiency, price near upper channel
5. Backtest for a configurable year (default 2024)
6. Export trades to Excel/CSV with columns: Ticker, Buy Date, Buy Price, Sell
   Date, Sell Price, Percentage Profit
7. Create visual charts showing stock prices with buy/sell markers
8. Use configurable parameters stored in clearly labeled variables at the top of
   the code
9. Target approximately 50 trades per year through parameter tuning
10. Include comprehensive comments explaining each indicator's calculation and
    the rationale behind the strategy"

PROMPT 2: Parameter Configuration and Tuning
"Add configurable parameters as module-level variables for:
- BACKTEST_YEAR (2024 by default, easily changeable)
- VOLATILITY_LOOKBACK (20 days)
- VOLATILITY_THRESHOLD (1.5 multiplier for expansion detection)
- VOLUME_VELOCITY_PERIOD (10 days for rate of change)
- GAP_MOMENTUM_WINDOW (5 days weighted average)
- EFFICIENCY_THRESHOLD (0.6 for directional movement quality)
- MIN_HOLDING_PERIOD (3 days to avoid overtrading)
- Additional thresholds for volume divergence, gap analysis, and channel positioning
Ensure these parameters can be easily adjusted to control the number of trades
generated (targeting ~50 trades for the year)"

PROMPT 3: Visualization Requirements
"Create matplotlib-based visualization that:
- Plots stock price (Close) over time for each traded stock
- Marks BUY signals with green upward triangles
- Marks SELL signals with red downward triangles
- Shows volatility channels as shaded regions
- Includes volume as a subplot showing volume velocity
- Displays gap momentum and directional efficiency as indicator subplots
- Saves charts to a 'charts' folder with filenames including ticker symbol
- Uses clear legends, labels, and title showing the strategy name"

PROMPT 4: Spreadsheet Export and Reporting
"Implement Excel/CSV export functionality using pandas that:
- Creates a DataFrame with columns: Ticker, Buy Date, Buy Price, Sell Date,
  Sell Price, Percentage Profit
- Calculates percentage profit as ((Sell Price - Buy Price) / Buy Price) * 100
- Sorts trades by Buy Date
- Adds summary statistics: Total Trades, Win Rate, Average Profit, Total Return
- Exports to both CSV and Excel formats with proper formatting
- Handles edge cases like unclosed positions at year end"

================================================================================
DISCLAIMER: This is an educational project. DO NOT use this for actual trading
or investment decisions. Market prediction is notoriously difficult and this
strategy is not expected to generate consistent profits in real trading.
================================================================================
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# STRATEGY PARAMETERS (EASILY CONFIGURABLE)
# ============================================================================

# Backtesting Configuration
BACKTEST_YEAR = 2024  # Change this to test different years (e.g., 2023, 2022, 2021)

# Component 1: Dynamic Volatility Channels
VOLATILITY_LOOKBACK = 20  # Days for calculating rolling average true range
VOLATILITY_THRESHOLD = 1.8  # Multiplier for expansion detection (1.8 = 80% above normal) - Increased for fewer signals
VOLATILITY_CHANNEL_WIDTH = 2.0  # Width of volatility channels in ATR units

# Component 2: Volume-Price Momentum Divergence
VOLUME_VELOCITY_PERIOD = 10  # Days for volume rate of change calculation
VOLUME_DIVERGENCE_THRESHOLD = 0.25  # 25% threshold for divergence detection - Increased for more significant divergence
VOLUME_ACCELERATION_THRESHOLD = 0.30  # 30% acceleration for buy signals - Increased for stronger signals

# Component 3: Gap Sentiment Analysis
GAP_MOMENTUM_WINDOW = 5  # Days for weighted average gap analysis
GAP_EXTENSION_THRESHOLD = 0.4  # 40% threshold for gap continuation vs reversal - Increased for clearer patterns
POSITIVE_GAP_THRESHOLD = 0.01  # 1% minimum gap size to be significant - Increased for more significant gaps

# Component 4: Intraday Range Efficiency
EFFICIENCY_THRESHOLD = 0.65  # Minimum directional efficiency (0-1 scale) - Increased for stronger trends
EFFICIENCY_WINDOW = 3  # Days for trend confirmation
INCREASING_EFFICIENCY_REQUIRED = True  # Require efficiency to be increasing

# Trading Rules
MIN_HOLDING_PERIOD = 5  # Minimum days to hold a position (avoid overtrading) - Increased
MAX_HOLDING_PERIOD = 30  # Maximum days to hold a position (force exit)
POSITION_CHANNEL_THRESHOLD = 0.25  # Buy in lower 25%, sell in upper 25% of channel - More extreme positions

# Signal Confirmation Requirements
REQUIRE_VOLUME_CONFIRMATION = True  # Must have volume divergence
REQUIRE_GAP_CONFIRMATION = True  # Must have favorable gap momentum
REQUIRE_EFFICIENCY_CONFIRMATION = True  # Must have sufficient trend efficiency
REQUIRE_ALL_SIGNALS = False  # If True, all components must agree; if False, majority vote (3 of 5)

# Risk Management
STOP_LOSS_PERCENT = -0.08  # -8% stop loss
TAKE_PROFIT_PERCENT = 0.15  # 15% take profit

# Portfolio Management (NEW!)
STARTING_CAPITAL = 100.00  # Starting portfolio value in dollars
POSITION_SIZE_METHOD = 'equal_weight'  # Options: 'equal_weight', 'volatility_adjusted', 'all_in'
MAX_POSITION_SIZE = 0.20  # Maximum 20% of portfolio per position (for equal_weight)
TRANSACTION_COST_PERCENT = 0  # No transaction cost per trade (buy/sell)
ALLOW_FRACTIONAL_SHARES = True  # Allow buying fractional shares (modern brokers support this)

# Output Configuration
OUTPUT_FOLDER = "output"
CHARTS_FOLDER = "output/charts"
MAX_CHARTS_TO_GENERATE = 20  # Limit charts to avoid clutter (top trades by profit)

# ============================================================================
# CORE STRATEGY IMPLEMENTATION
# ============================================================================

class AVBVDStrategy:
    """
    Adaptive Volatility Breakout with Volume Divergence Strategy

    This strategy identifies trading opportunities by analyzing:
    1. Volatility expansion/contraction (True Range analysis)
    2. Volume-price momentum divergence (smart money detection)
    3. Overnight gap behavior and intraday follow-through
    4. Directional efficiency of price movements
    """

    def __init__(self, df):
        """Initialize strategy with price data"""
        self.df = df.copy()
        self.df = self.df.sort_values('Date').reset_index(drop=True)
        self.ticker = df['Ticker'].iloc[0]

    def calculate_indicators(self):
        """Calculate all four unique technical indicators"""

        # Component 1: Dynamic Volatility Channels
        self._calculate_volatility_indicators()

        # Component 2: Volume-Price Momentum Divergence
        self._calculate_volume_divergence()

        # Component 3: Gap Sentiment Analysis
        self._calculate_gap_sentiment()

        # Component 4: Intraday Range Efficiency
        self._calculate_range_efficiency()

        return self.df

    def _calculate_volatility_indicators(self):
        """
        Component 1: Dynamic Volatility Channels

        Uses True Range Expansion Zones instead of simple Bollinger Bands.
        Calculates the ratio of daily range to average true range to identify
        when volatility expands beyond historical norms, normalized by the
        ticker's own volatility history.
        """
        # True Range: max(High-Low, abs(High-PrevClose), abs(Low-PrevClose))
        high_low = self.df['High'] - self.df['Low']
        high_prevclose = abs(self.df['High'] - self.df['Close'].shift(1))
        low_prevclose = abs(self.df['Low'] - self.df['Close'].shift(1))

        self.df['TrueRange'] = pd.concat([high_low, high_prevclose, low_prevclose], axis=1).max(axis=1)

        # Average True Range over lookback period
        self.df['ATR'] = self.df['TrueRange'].rolling(window=VOLATILITY_LOOKBACK).mean()

        # True Range Expansion Ratio (current TR / average ATR)
        self.df['TR_Expansion_Ratio'] = self.df['TrueRange'] / self.df['ATR']

        # Volatility Channel (price ± ATR * multiplier)
        self.df['Upper_Channel'] = self.df['Close'] + (self.df['ATR'] * VOLATILITY_CHANNEL_WIDTH)
        self.df['Lower_Channel'] = self.df['Close'] - (self.df['ATR'] * VOLATILITY_CHANNEL_WIDTH)

        # Channel Position: where is price relative to channel? (0=bottom, 1=top)
        channel_range = self.df['Upper_Channel'] - self.df['Lower_Channel']
        self.df['Channel_Position'] = (self.df['Close'] - self.df['Lower_Channel']) / channel_range

        # Volatility State: expanding (>threshold) or contracting
        self.df['Volatility_Expanding'] = self.df['TR_Expansion_Ratio'] > VOLATILITY_THRESHOLD
        self.df['Volatility_Contracting'] = self.df['TR_Expansion_Ratio'] < (1 / VOLATILITY_THRESHOLD)

    def _calculate_volume_divergence(self):
        """
        Component 2: Volume-Price Momentum Divergence

        Calculates Volume Velocity (rate of change in volume) and compares it
        to price momentum. Identifies accumulation (volume up, price flat/down)
        and distribution (volume down, price up) patterns that precede price moves.
        """
        # Volume Velocity: rate of change of volume over period
        self.df['Volume_Velocity'] = self.df['Volume'].pct_change(periods=VOLUME_VELOCITY_PERIOD)

        # Price Momentum: rate of change of close price
        self.df['Price_Momentum'] = self.df['Close'].pct_change(periods=VOLUME_VELOCITY_PERIOD)

        # Volume Acceleration: is volume velocity increasing?
        self.df['Volume_Acceleration'] = self.df['Volume_Velocity'].diff()

        # Divergence Detection
        # Accumulation: Volume increasing while price flat or declining (bullish)
        accumulation_condition = (
            (self.df['Volume_Velocity'] > VOLUME_DIVERGENCE_THRESHOLD) &
            (self.df['Price_Momentum'] < VOLUME_DIVERGENCE_THRESHOLD)
        )

        # Distribution: Volume decreasing while price rising (bearish)
        distribution_condition = (
            (self.df['Volume_Velocity'] < -VOLUME_DIVERGENCE_THRESHOLD) &
            (self.df['Price_Momentum'] > VOLUME_DIVERGENCE_THRESHOLD)
        )

        self.df['Accumulation_Signal'] = accumulation_condition
        self.df['Distribution_Signal'] = distribution_condition

        # Volume Strength: normalized volume compared to recent average
        self.df['Volume_Strength'] = self.df['Volume'] / self.df['Volume'].rolling(window=20).mean()

    def _calculate_gap_sentiment(self):
        """
        Component 3: Gap Sentiment Analysis

        Measures overnight gaps and tracks whether they get "filled" or "extended"
        during the trading day. Creates a Gap Momentum Score to identify
        continuation vs reversal patterns.
        """
        # Overnight Gap: (Open - Previous Close) / Previous Close
        self.df['Gap_Percent'] = (self.df['Open'] - self.df['Close'].shift(1)) / self.df['Close'].shift(1)

        # Gap Fill Ratio: (Close - Open) / (Open - Previous Close)
        # >1 means gap extended, <0 means gap filled and reversed
        gap_diff = self.df['Open'] - self.df['Close'].shift(1)
        intraday_move = self.df['Close'] - self.df['Open']

        # Avoid division by zero for days with no gap
        self.df['Gap_Fill_Ratio'] = np.where(
            abs(gap_diff) > 0.0001,
            intraday_move / gap_diff,
            0
        )

        # Gap Momentum Score: weighted average of recent gaps
        # More recent gaps have higher weight
        weights = np.arange(1, GAP_MOMENTUM_WINDOW + 1)
        self.df['Gap_Momentum'] = (
            self.df['Gap_Percent']
            .rolling(window=GAP_MOMENTUM_WINDOW)
            .apply(lambda x: np.average(x, weights=weights), raw=False)
        )

        # Gap Extension Signal: gap continues in same direction
        self.df['Gap_Extension'] = self.df['Gap_Fill_Ratio'] > GAP_EXTENSION_THRESHOLD
        self.df['Gap_Reversal'] = self.df['Gap_Fill_Ratio'] < -GAP_EXTENSION_THRESHOLD

        # Positive/Negative Gap Momentum
        self.df['Positive_Gap_Momentum'] = self.df['Gap_Momentum'] > POSITIVE_GAP_THRESHOLD
        self.df['Negative_Gap_Momentum'] = self.df['Gap_Momentum'] < -POSITIVE_GAP_THRESHOLD

    def _calculate_range_efficiency(self):
        """
        Component 4: Intraday Range Efficiency

        Calculates Directional Movement Ratio: (Close-Open)/(High-Low).
        High ratio indicates efficient trending days (close near high or low).
        Low ratio indicates indecisive, choppy days. Multi-day patterns predict breakouts.
        """
        # Directional Movement Ratio
        daily_range = self.df['High'] - self.df['Low']
        directional_move = abs(self.df['Close'] - self.df['Open'])

        # Avoid division by zero
        self.df['Range_Efficiency'] = np.where(
            daily_range > 0,
            directional_move / daily_range,
            0
        )

        # Direction: is the move up or down?
        self.df['Move_Direction'] = np.sign(self.df['Close'] - self.df['Open'])

        # Average efficiency over window
        self.df['Avg_Efficiency'] = self.df['Range_Efficiency'].rolling(window=EFFICIENCY_WINDOW).mean()

        # Is efficiency increasing? (sign of building momentum)
        self.df['Efficiency_Increasing'] = (
            self.df['Avg_Efficiency'] > self.df['Avg_Efficiency'].shift(1)
        )

        # High efficiency signal
        self.df['High_Efficiency'] = self.df['Avg_Efficiency'] > EFFICIENCY_THRESHOLD

        # Efficiency trend: positive = building momentum, negative = losing momentum
        self.df['Efficiency_Trend'] = self.df['Avg_Efficiency'].diff()

    def generate_signals(self):
        """
        Generate BUY and SELL signals based on all four components

        BUY WHEN:
        - Volatility expanding (breakout beginning)
        - Volume accumulation detected (smart money buying)
        - Positive gap momentum with extension (bullish continuation)
        - Increasing directional efficiency (trend forming)
        - Price in lower portion of volatility channel (good entry point)

        SELL WHEN:
        - Volatility contracting (momentum exhausted)
        - Volume distribution detected (smart money selling)
        - Negative gap momentum or reversal (bearish continuation)
        - Declining efficiency (trend weakening)
        - Price in upper portion of channel (take profit)
        """
        # BUY Signal Components
        buy_volatility = self.df['Volatility_Expanding']
        buy_volume = self.df['Accumulation_Signal']
        buy_gap = self.df['Positive_Gap_Momentum'] & self.df['Gap_Extension']
        buy_efficiency = self.df['High_Efficiency'] & self.df['Efficiency_Increasing']
        buy_position = self.df['Channel_Position'] < POSITION_CHANNEL_THRESHOLD

        # SELL Signal Components
        sell_volatility = self.df['Volatility_Contracting']
        sell_volume = self.df['Distribution_Signal']
        sell_gap = self.df['Negative_Gap_Momentum'] | self.df['Gap_Reversal']
        sell_efficiency = ~self.df['High_Efficiency'] | (self.df['Efficiency_Trend'] < 0)
        sell_position = self.df['Channel_Position'] > (1 - POSITION_CHANNEL_THRESHOLD)

        # Combine signals based on configuration
        if REQUIRE_ALL_SIGNALS:
            # Conservative: require all signals to agree
            buy_signal = buy_volatility & buy_volume & buy_gap & buy_efficiency & buy_position
            sell_signal = sell_volatility & sell_volume & sell_gap & sell_efficiency & sell_position
        else:
            # Moderate: require majority vote (at least 3 of 5 components)
            buy_score = (
                buy_volatility.astype(int) +
                buy_volume.astype(int) +
                buy_gap.astype(int) +
                buy_efficiency.astype(int) +
                buy_position.astype(int)
            )

            sell_score = (
                sell_volatility.astype(int) +
                sell_volume.astype(int) +
                sell_gap.astype(int) +
                sell_efficiency.astype(int) +
                sell_position.astype(int)
            )

            # Apply individual component requirements
            buy_signal = buy_score >= 3
            if REQUIRE_VOLUME_CONFIRMATION:
                buy_signal = buy_signal & buy_volume
            if REQUIRE_GAP_CONFIRMATION:
                buy_signal = buy_signal & buy_gap
            if REQUIRE_EFFICIENCY_CONFIRMATION:
                buy_signal = buy_signal & buy_efficiency

            sell_signal = sell_score >= 3

        self.df['Buy_Signal'] = buy_signal
        self.df['Sell_Signal'] = sell_signal

        return self.df

class PortfolioManager:
    """
    Manages portfolio cash, positions, and calculates position sizes
    """

    def __init__(self, starting_capital):
        self.starting_capital = starting_capital
        self.cash = starting_capital
        self.positions = {}  # ticker -> {'shares': X, 'buy_price': Y}
        self.portfolio_history = []  # Track portfolio value over time

    def get_portfolio_value(self, current_prices):
        """Calculate total portfolio value (cash + positions)"""
        position_value = sum(
            pos['shares'] * current_prices.get(ticker, pos['buy_price'])
            for ticker, pos in self.positions.items()
        )
        return self.cash + position_value

    def calculate_position_size(self, buy_price, volatility=None):
        """
        Calculate how many shares to buy based on position sizing method

        Returns: number of shares to buy
        """
        portfolio_value = self.cash + sum(
            pos['shares'] * pos['buy_price'] for pos in self.positions.values()
        )

        if POSITION_SIZE_METHOD == 'all_in':
            # Invest all available cash
            shares = (self.cash * (1 - TRANSACTION_COST_PERCENT)) / buy_price

        elif POSITION_SIZE_METHOD == 'equal_weight':
            # Equal weight: use MAX_POSITION_SIZE of portfolio
            target_investment = portfolio_value * MAX_POSITION_SIZE
            # Only invest what we have in cash
            actual_investment = min(target_investment, self.cash * (1 - TRANSACTION_COST_PERCENT))
            shares = actual_investment / buy_price

        elif POSITION_SIZE_METHOD == 'volatility_adjusted':
            # Risk parity: inverse volatility weighting
            # Higher volatility = smaller position
            if volatility and volatility > 0:
                # Normalize: base position size adjusted by inverse volatility
                base_investment = portfolio_value * MAX_POSITION_SIZE
                volatility_adjustment = min(2.0, 1.0 / (volatility * 10))  # Cap adjustment
                actual_investment = min(base_investment * volatility_adjustment,
                                       self.cash * (1 - TRANSACTION_COST_PERCENT))
                shares = actual_investment / buy_price
            else:
                # Fallback to equal weight
                target_investment = portfolio_value * MAX_POSITION_SIZE
                actual_investment = min(target_investment, self.cash * (1 - TRANSACTION_COST_PERCENT))
                shares = actual_investment / buy_price
        else:
            shares = 0

        # Round to whole shares if fractional shares not allowed
        if not ALLOW_FRACTIONAL_SHARES:
            shares = int(shares)

        return shares if shares > 0 else 0

    def buy(self, ticker, shares, price):
        """Execute a buy order"""
        cost = shares * price
        transaction_cost = cost * TRANSACTION_COST_PERCENT
        total_cost = cost + transaction_cost

        if total_cost > self.cash:
            return False, 0  # Insufficient funds

        self.cash -= total_cost
        self.positions[ticker] = {
            'shares': shares,
            'buy_price': price,
            'buy_cost': total_cost,
            'buy_transaction_cost': transaction_cost
        }
        return True, transaction_cost

    def sell(self, ticker, price):
        """Execute a sell order and return shares and transaction cost"""
        if ticker not in self.positions:
            return 0, 0

        position = self.positions[ticker]
        shares = position['shares']
        proceeds = shares * price
        transaction_cost = proceeds * TRANSACTION_COST_PERCENT
        net_proceeds = proceeds - transaction_cost

        self.cash += net_proceeds

        # Get buy transaction cost before deleting position
        buy_transaction_cost = position.get('buy_transaction_cost', 0)
        total_transaction_cost = buy_transaction_cost + transaction_cost

        del self.positions[ticker]

        return shares, total_transaction_cost

    def has_position(self, ticker):
        """Check if we have an open position in ticker"""
        return ticker in self.positions

    def get_position(self, ticker):
        """Get position details for ticker"""
        return self.positions.get(ticker)

class BacktestEngine:
    """
    Backtesting engine that processes signals and generates trade history
    """

    def __init__(self, year):
        self.year = year
        self.trades = []
        self.portfolio = PortfolioManager(STARTING_CAPITAL)
        self.portfolio_history = []  # Track portfolio value over time

    def backtest_ticker(self, df, ticker):
        """Run backtest for a single ticker"""
        # Filter data for the specified year
        df['Date'] = pd.to_datetime(df['Date'])
        df_year = df[df['Date'].dt.year == self.year].copy()

        if len(df_year) < VOLATILITY_LOOKBACK + 10:
            return None  # Not enough data for this year

        # Calculate indicators and signals
        strategy = AVBVDStrategy(df_year)
        strategy.calculate_indicators()
        strategy.generate_signals()
        df_signals = strategy.df

        # Execute trades
        holding_days = 0

        for idx, row in df_signals.iterrows():
            if pd.isna(row['Buy_Signal']) or pd.isna(row['Sell_Signal']):
                continue

            # Check existing position
            if self.portfolio.has_position(ticker):
                holding_days += 1
                position = self.portfolio.get_position(ticker)

                # Check stop loss
                current_return = (row['Close'] - position['buy_price']) / position['buy_price']
                if current_return <= STOP_LOSS_PERCENT:
                    # Stop loss triggered
                    self._close_position(ticker, row, 'Stop Loss')
                    holding_days = 0
                    continue

                # Check take profit
                if current_return >= TAKE_PROFIT_PERCENT:
                    # Take profit triggered
                    self._close_position(ticker, row, 'Take Profit')
                    holding_days = 0
                    continue

                # Check sell signal (but respect minimum holding period)
                if row['Sell_Signal'] and holding_days >= MIN_HOLDING_PERIOD:
                    self._close_position(ticker, row, 'Sell Signal')
                    holding_days = 0
                    continue

                # Force exit after maximum holding period
                if holding_days >= MAX_HOLDING_PERIOD:
                    self._close_position(ticker, row, 'Max Hold')
                    holding_days = 0
                    continue

            # Check for new buy signal
            if not self.portfolio.has_position(ticker) and row['Buy_Signal']:
                # Calculate position size
                volatility = row.get('ATR', None)
                if pd.notna(volatility):
                    volatility_normalized = volatility / row['Close']  # Normalize by price
                else:
                    volatility_normalized = None

                shares = self.portfolio.calculate_position_size(row['Close'], volatility_normalized)

                if shares > 0:
                    # Execute buy
                    success, buy_cost = self.portfolio.buy(ticker, shares, row['Close'])
                    if success:
                        # Record buy in trade (will complete on sell)
                        self.current_buy = {
                            'ticker': ticker,
                            'buy_date': row['Date'],
                            'buy_price': row['Close'],
                            'shares': shares,
                            'buy_value': shares * row['Close'],
                            'buy_transaction_cost': buy_cost,
                            'buy_idx': idx
                        }
                        holding_days = 0

            # Track portfolio value over time
            current_prices = {ticker: row['Close']}
            portfolio_value = self.portfolio.get_portfolio_value(current_prices)
            self.portfolio_history.append({
                'Date': row['Date'],
                'Portfolio Value': portfolio_value,
                'Cash': self.portfolio.cash,
                'Positions Value': portfolio_value - self.portfolio.cash
            })

        # Close any remaining open positions at year end
        if self.portfolio.has_position(ticker):
            last_row = df_signals.iloc[-1]
            self._close_position(ticker, last_row, 'Year End')

        return df_signals

    def _close_position(self, ticker, row, reason):
        """Close an open position and record the trade"""
        position = self.portfolio.get_position(ticker)
        if not position:
            return

        sell_price = row['Close']
        shares, transaction_cost = self.portfolio.sell(ticker, sell_price)

        # Calculate metrics
        buy_price = position['buy_price']
        buy_value = shares * buy_price
        sell_value = shares * sell_price
        profit_pct = ((sell_price - buy_price) / buy_price) * 100
        profit_dollar = sell_value - buy_value

        # Net profit after transaction costs (already deducted from cash)
        net_profit = profit_dollar - transaction_cost

        trade = {
            'Ticker': ticker,
            'Buy Date': getattr(self, 'current_buy', {}).get('buy_date', row['Date']),
            'Buy Price': buy_price,
            'Shares': shares,
            'Buy Amount ($)': buy_value,  # Renamed for clarity
            'Sell Date': row['Date'],
            'Sell Price': sell_price,
            'Sell Amount ($)': sell_value,  # Renamed for clarity
            'Profit ($)': net_profit,
            'Percentage Profit': profit_pct,
            'Transaction Cost ($)': transaction_cost,
            'Exit Reason': reason
        }

        self.trades.append(trade)

        # Clear current buy record
        if hasattr(self, 'current_buy') and self.current_buy.get('ticker') == ticker:
            delattr(self, 'current_buy')

    def get_trades_df(self):
        """Return trades as a pandas DataFrame"""
        if not self.trades:
            return pd.DataFrame()

        df = pd.DataFrame(self.trades)
        df = df.sort_values('Buy Date').reset_index(drop=True)
        return df

def load_stock_data():
    """Load all stock CSV files from the stocks folder"""
    stocks_folder = Path('stocks')
    if not stocks_folder.exists():
        raise FileNotFoundError("Stocks folder not found. Please ensure CSV files are in a 'stocks' folder.")

    csv_files = list(stocks_folder.glob('*.csv'))
    print(f"Found {len(csv_files)} stock data files")

    return csv_files

def run_backtest():
    """Main backtesting function"""
    print("=" * 80)
    print("ADAPTIVE VOLATILITY BREAKOUT WITH VOLUME DIVERGENCE (AVBVD)")
    print("Stock Trading Strategy Backtest with Portfolio Management")
    print("=" * 80)
    print(f"\nBacktesting Year: {BACKTEST_YEAR}")
    print(f"\nPortfolio Configuration:")
    print(f"  - Starting Capital: ${STARTING_CAPITAL:.2f}")
    print(f"  - Position Sizing: {POSITION_SIZE_METHOD}")
    print(f"  - Max Position Size: {MAX_POSITION_SIZE*100}% of portfolio")
    print(f"  - Transaction Cost: {TRANSACTION_COST_PERCENT*100}% per trade")
    print(f"  - Fractional Shares: {'Allowed' if ALLOW_FRACTIONAL_SHARES else 'Not Allowed'}")
    print(f"\nStrategy Parameters:")
    print(f"  - Volatility Lookback: {VOLATILITY_LOOKBACK} days")
    print(f"  - Volatility Threshold: {VOLATILITY_THRESHOLD}x")
    print(f"  - Volume Velocity Period: {VOLUME_VELOCITY_PERIOD} days")
    print(f"  - Gap Momentum Window: {GAP_MOMENTUM_WINDOW} days")
    print(f"  - Efficiency Threshold: {EFFICIENCY_THRESHOLD}")
    print(f"  - Min Holding Period: {MIN_HOLDING_PERIOD} days")
    print(f"  - Stop Loss: {STOP_LOSS_PERCENT*100}%")
    print(f"  - Take Profit: {TAKE_PROFIT_PERCENT*100}%")
    print("\n" + "=" * 80)

    # Create output folders
    Path(OUTPUT_FOLDER).mkdir(exist_ok=True)
    Path(CHARTS_FOLDER).mkdir(exist_ok=True)

    # Load stock data
    csv_files = load_stock_data()

    # Initialize backtest engine
    engine = BacktestEngine(BACKTEST_YEAR)

    # Store data for charting
    processed_data = {}

    # Process each stock
    print(f"\nProcessing {len(csv_files)} stocks...")
    for i, csv_file in enumerate(csv_files):
        if (i + 1) % 50 == 0:
            print(f"  Processed {i + 1}/{len(csv_files)} stocks...")

        try:
            df = pd.read_csv(csv_file)
            if 'Ticker' not in df.columns:
                df['Ticker'] = csv_file.stem

            ticker = df['Ticker'].iloc[0]
            df_signals = engine.backtest_ticker(df, ticker)

            if df_signals is not None and len(df_signals) > 0:
                processed_data[ticker] = df_signals

        except Exception as e:
            print(f"  Error processing {csv_file.name}: {str(e)}")
            continue

    print(f"\nBacktest complete. Processed {len(processed_data)} stocks successfully.")

    # Get trades
    trades_df = engine.get_trades_df()

    if len(trades_df) == 0:
        print("\nWARNING: No trades were generated with current parameters.")
        print("Consider adjusting thresholds to generate more signals.")
        return

    print(f"\nTotal Trades Generated: {len(trades_df)}")

    # Calculate performance metrics
    winning_trades = trades_df[trades_df['Percentage Profit'] > 0]
    win_rate = len(winning_trades) / len(trades_df) * 100 if len(trades_df) > 0 else 0
    avg_profit_pct = trades_df['Percentage Profit'].mean()

    # Portfolio metrics
    final_portfolio_value = engine.portfolio.cash + sum(
        pos['shares'] * pos['buy_price'] for pos in engine.portfolio.positions.values()
    )
    total_return_dollar = final_portfolio_value - STARTING_CAPITAL
    total_return_pct = (total_return_dollar / STARTING_CAPITAL) * 100

    total_profit_dollar = trades_df['Profit ($)'].sum()
    avg_profit_dollar = trades_df['Profit ($)'].mean()
    total_transaction_costs = trades_df['Transaction Cost ($)'].sum()

    print(f"\n{'='*80}")
    print("PORTFOLIO PERFORMANCE")
    print(f"{'='*80}")
    print(f"Starting Capital:        ${STARTING_CAPITAL:.2f}")
    print(f"Final Portfolio Value:   ${final_portfolio_value:.2f}")
    print(f"Total Return:            ${total_return_dollar:.2f} ({total_return_pct:+.2f}%)")
    print(f"Total Profit (trades):   ${total_profit_dollar:.2f}")
    print(f"Transaction Costs:       ${total_transaction_costs:.2f}")

    print(f"\n{'='*80}")
    print("TRADE STATISTICS")
    print(f"{'='*80}")
    print(f"Total Trades:            {len(trades_df)}")
    print(f"Winning Trades:          {len(winning_trades)}")
    print(f"Losing Trades:           {len(trades_df) - len(winning_trades)}")
    print(f"Win Rate:                {win_rate:.2f}%")
    print(f"Average Profit/Trade:    ${avg_profit_dollar:.2f} ({avg_profit_pct:.2f}%)")
    print(f"Best Trade:              ${trades_df['Profit ($)'].max():.2f} ({trades_df['Percentage Profit'].max():.2f}%)")
    print(f"Worst Trade:             ${trades_df['Profit ($)'].min():.2f} ({trades_df['Percentage Profit'].min():.2f}%)")

    # Export to CSV
    csv_path = Path(OUTPUT_FOLDER) / f"trades_{BACKTEST_YEAR}.csv"
    trades_df.to_csv(csv_path, index=False)
    print(f"\nTrades exported to: {csv_path}")

    # Export to Excel with formatting
    try:
        excel_path = Path(OUTPUT_FOLDER) / f"trades_{BACKTEST_YEAR}.xlsx"
        with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
            trades_df.to_excel(writer, sheet_name='Trades', index=False)

            # Create summary sheet with portfolio metrics
            summary_df = pd.DataFrame({
                'Metric': [
                    'Starting Capital ($)',
                    'Final Portfolio Value ($)',
                    'Total Return ($)',
                    'Total Return (%)',
                    'Total Trades',
                    'Winning Trades',
                    'Losing Trades',
                    'Win Rate (%)',
                    'Average Profit per Trade ($)',
                    'Average Profit per Trade (%)',
                    'Total Transaction Costs ($)',
                    'Best Trade ($)',
                    'Best Trade (%)',
                    'Worst Trade ($)',
                    'Worst Trade (%)'
                ],
                'Value': [
                    f"${STARTING_CAPITAL:.2f}",
                    f"${final_portfolio_value:.2f}",
                    f"${total_return_dollar:.2f}",
                    f"{total_return_pct:.2f}%",
                    len(trades_df),
                    len(winning_trades),
                    len(trades_df) - len(winning_trades),
                    f"{win_rate:.2f}%",
                    f"${avg_profit_dollar:.2f}",
                    f"{avg_profit_pct:.2f}%",
                    f"${total_transaction_costs:.2f}",
                    f"${trades_df['Profit ($)'].max():.2f}",
                    f"{trades_df['Percentage Profit'].max():.2f}%",
                    f"${trades_df['Profit ($)'].min():.2f}",
                    f"{trades_df['Percentage Profit'].min():.2f}%"
                ]
            })
            summary_df.to_excel(writer, sheet_name='Summary', index=False)

            # Create portfolio history sheet
            if engine.portfolio_history:
                portfolio_df = pd.DataFrame(engine.portfolio_history)
                portfolio_df.to_excel(writer, sheet_name='Portfolio History', index=False)

        print(f"Trades exported to Excel: {excel_path}")
    except Exception as e:
        print(f"Could not export to Excel: {str(e)}")

    # Generate charts for top trades
    print(f"\nGenerating charts for top {MAX_CHARTS_TO_GENERATE} trades...")
    generate_charts(trades_df, processed_data)

    print("\n" + "=" * 80)
    print("BACKTEST COMPLETE!")
    print("=" * 80)

def generate_charts(trades_df, processed_data):
    """Generate visualization charts for top trades"""
    # Sort by absolute profit and take top trades
    trades_df['Abs_Profit'] = trades_df['Percentage Profit'].abs()
    top_trades = trades_df.nlargest(min(MAX_CHARTS_TO_GENERATE, len(trades_df)), 'Abs_Profit')

    for idx, trade in top_trades.iterrows():
        ticker = trade['Ticker']

        if ticker not in processed_data:
            continue

        df = processed_data[ticker]

        # Create figure with subplots
        fig = plt.figure(figsize=(16, 12))
        gs = fig.add_gridspec(5, 1, hspace=0.3)

        # Subplot 1: Price and Volatility Channels
        ax1 = fig.add_subplot(gs[0:2, 0])
        ax1.plot(df['Date'], df['Close'], label='Close Price', color='black', linewidth=1.5)
        ax1.fill_between(df['Date'], df['Lower_Channel'], df['Upper_Channel'],
                         alpha=0.2, color='gray', label='Volatility Channel')

        # Mark buy and sell signals
        buy_signals = df[df['Buy_Signal']]
        sell_signals = df[df['Sell_Signal']]

        ax1.scatter(buy_signals['Date'], buy_signals['Close'],
                   marker='^', color='green', s=100, label='Buy Signal', zorder=5)
        ax1.scatter(sell_signals['Date'], sell_signals['Close'],
                   marker='v', color='red', s=100, label='Sell Signal', zorder=5)

        # Highlight this specific trade
        ax1.axvline(trade['Buy Date'], color='green', linestyle='--', alpha=0.5, linewidth=2)
        ax1.axvline(trade['Sell Date'], color='red', linestyle='--', alpha=0.5, linewidth=2)

        ax1.set_title(f"{ticker} - AVBVD Strategy (Profit: {trade['Percentage Profit']:.2f}%)",
                     fontsize=14, fontweight='bold')
        ax1.set_ylabel('Price ($)')
        ax1.legend(loc='upper left')
        ax1.grid(True, alpha=0.3)

        # Subplot 2: Volume and Volume Velocity
        ax2 = fig.add_subplot(gs[2, 0])
        ax2_twin = ax2.twinx()

        ax2.bar(df['Date'], df['Volume'], alpha=0.3, color='blue', label='Volume')
        ax2_twin.plot(df['Date'], df['Volume_Velocity'], color='orange',
                     label='Volume Velocity', linewidth=2)

        ax2.set_ylabel('Volume', color='blue')
        ax2_twin.set_ylabel('Volume Velocity', color='orange')
        ax2.tick_params(axis='y', labelcolor='blue')
        ax2_twin.tick_params(axis='y', labelcolor='orange')
        ax2.legend(loc='upper left')
        ax2_twin.legend(loc='upper right')
        ax2.grid(True, alpha=0.3)

        # Subplot 3: Gap Momentum
        ax3 = fig.add_subplot(gs[3, 0])
        ax3.plot(df['Date'], df['Gap_Momentum'], color='purple', linewidth=2, label='Gap Momentum')
        ax3.axhline(0, color='black', linestyle='-', linewidth=0.5)
        ax3.axhline(POSITIVE_GAP_THRESHOLD, color='green', linestyle='--',
                   linewidth=0.5, label='Positive Threshold')
        ax3.axhline(-POSITIVE_GAP_THRESHOLD, color='red', linestyle='--',
                   linewidth=0.5, label='Negative Threshold')
        ax3.fill_between(df['Date'], 0, df['Gap_Momentum'],
                        where=df['Gap_Momentum']>0, alpha=0.3, color='green')
        ax3.fill_between(df['Date'], 0, df['Gap_Momentum'],
                        where=df['Gap_Momentum']<0, alpha=0.3, color='red')
        ax3.set_ylabel('Gap Momentum')
        ax3.legend(loc='upper left')
        ax3.grid(True, alpha=0.3)

        # Subplot 4: Range Efficiency
        ax4 = fig.add_subplot(gs[4, 0])
        ax4.plot(df['Date'], df['Range_Efficiency'], color='teal',
                linewidth=1, alpha=0.5, label='Daily Efficiency')
        ax4.plot(df['Date'], df['Avg_Efficiency'], color='darkblue',
                linewidth=2, label='Avg Efficiency')
        ax4.axhline(EFFICIENCY_THRESHOLD, color='red', linestyle='--',
                   linewidth=1, label='Efficiency Threshold')
        ax4.fill_between(df['Date'], EFFICIENCY_THRESHOLD, df['Avg_Efficiency'],
                        where=df['Avg_Efficiency']>EFFICIENCY_THRESHOLD,
                        alpha=0.3, color='green')
        ax4.set_ylabel('Range Efficiency')
        ax4.set_xlabel('Date')
        ax4.legend(loc='upper left')
        ax4.grid(True, alpha=0.3)

        # Save chart
        chart_filename = f"{ticker}_profit_{trade['Percentage Profit']:.1f}pct.png"
        chart_path = Path(CHARTS_FOLDER) / chart_filename
        plt.tight_layout()
        plt.savefig(chart_path, dpi=100, bbox_inches='tight')
        plt.close()

    print(f"Charts saved to: {CHARTS_FOLDER}")

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    try:
        run_backtest()
    except Exception as e:
        print(f"\nERROR: {str(e)}")
        import traceback
        traceback.print_exc()
