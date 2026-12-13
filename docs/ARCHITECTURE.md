# Architecture Overview - v175 Enhanced

## High-Level Design
Modular, paper-only cryptocurrency trading information system emphasizing:

1. **Data Layer**: Synthetic OHLCV generation (default) or future real market data via CCXT (public endpoints). Asset-class aware volatility.
2. **Strategy Layer**: Multi-factor adaptive signal generation with per-asset-class weighting, multi-window regime detection, and extensive technical indicators (including Hull MA, Fisher, **TSI proxy**, entropy anomaly).
3. **Security Layer**: Zero-trust utilities - secret redaction (further expanded), HMAC-signed Merkle audit logs with integrity verification, rate limiting, circuit breakers, input validation (OHLC sanity), encryption stubs, basic secret scanner.
4. **CLI / Orchestration**: Simple command-line interface for demo runs, integrating all layers with audit trails.

## Asset Classes Supported
- major, mid_alt, small_alt, large_alt, defi, stable, high_vol, perp, yield, options_proxy, meme

## Security Principles
- No live order execution or withdrawal scopes
- Secrets only via environment (never hardcoded)
- Comprehensive redaction of API keys, tokens, private keys, addresses, JWTs, cloud credentials, Discord bots, Azure, Telegram, GCP, Solana, additional exchanges, etc.
- Audit every significant action with chain of hashes and HMACs
- Circuit breakers and rate limits to prevent abuse in research settings
- Synthetic data for safe CI and agent development (inspired by AI coding-agent harness patterns from zeekiankok92)

## Extensibility
- Add new indicators in strategies.py
- Plug in real data collectors
- Expand anomaly detection
- Integrate notifications or backtesting frameworks

## References
Builds upon prior versions (v174 and earlier) and modular patterns from AI agent harness examples.
