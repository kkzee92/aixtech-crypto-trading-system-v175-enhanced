# AIxTech Crypto Trading System v175-Enhanced

> Enhanced paper-only automated cryptocurrency trading information system with advanced multi-factor adaptive strategies per asset class (incl. Hull MA, Fisher Transform, **True Strength Index (TSI) proxy**, enhanced entropy anomaly, refined multi-window regime detection), advanced anomaly detection, and strengthened zero-trust cyber and data security architecture. Research and educational purposes only. Builds on v174 and prior + agent harness patterns from zeekiankok92.

**Disclaimer:** No live order execution, no withdrawal permissions, no financial advice. Cryptocurrency trading involves substantial risk of loss. This is a paper-only information and signal system.

## Overview
Further enhancements over v174:

- Refined asset-class strategies with improved adaptive weighting based on regime (including multi-window consensus), additional TSI proxy for momentum confirmation
- Enhanced regime detection with multi-window (short/medium/long) agreement
- Advanced risk gates with expanded anomaly vetoes including entropy and TSI extremes
- Strengthened zero-trust security: further expanded secret redaction (additional patterns for more exchanges, cloud providers), improved HMAC-signed Merkle audit logs
- Support for more asset classes: major, mid_alt, small_alt, large_alt, defi, stable, high_vol, perp, yield, options_proxy, meme
- Synthetic data mode by default for CI and safe development

## Quick Start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m crypto_trading demo
PYTHONPATH=src python -m crypto_trading demo --asset-class defi
PYTHONPATH=src python -m crypto_trading demo --asset-class perp
```

## Architecture
See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Strategies
See [docs/trading-strategies.md](docs/trading-strategies.md).

## Security
See [SECURITY.md](SECURITY.md).

## Licence
MIT
