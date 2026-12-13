# Trading Strategies - v175 Enhanced

## Overview
Multi-factor adaptive strategies tailored per asset class. Combines trend, momentum, volatility, volume, and regime information into a scored signal (buy/sell/hold).

## Key Indicators
- RSI, MACD histogram, Bollinger %B, Keltner Channel position
- Stochastic, Williams %R
- ATR, ADX proxy, Ichimoku cloud proxy (with strength)
- Aroon oscillator, Chaikin Money Flow
- Supertrend proxy, Donchian breakout
- Parabolic SAR proxy, VWAP deviation
- CCI, ROC, MFI, Elder Force Index
- Stochastic RSI, Awesome Oscillator, Pivot Points
- Hull Moving Average (HMA) proxy, Fisher Transform proxy
- **True Strength Index (TSI) proxy**
- Multi-horizon EMAs, enhanced volume delta, liquidity proxy
- Funding rate proxy (for perps)
- Entropy proxy for anomaly detection
- Multi-window regime consensus

## Regime Classification
- trending / volatile_trending / high_vol / ranging
- Multi-window (short/medium/long) agreement for higher confidence
- Adapts thresholds and weights accordingly

## Asset-Class Specific Weighting
Weights tuned per class with refinements for new indicators (TSI, multi-window).

## Scoring & Signals
- Composite score with tanh-normalized contributions and trend filter
- Adaptive threshold based on volatility
- Anomaly veto: extreme vol, volume spikes, residual, CCI/MFI/StochRSI/TSI extremes, entropy shocks dampen score
- Outputs structured signal dict with component values

## Risk Notes
All signals are informational only. Always validate with backtesting, paper trading, and risk management. No execution logic included.
