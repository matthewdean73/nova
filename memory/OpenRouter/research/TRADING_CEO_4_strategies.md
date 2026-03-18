TRADING CEO 4 STRATEGIES – PAPER TEST (Kraken)

Context
- Total capital available for paper testing: $15 (ETH position $5 locked; remaining $15 to allocate for tests)
- Objective: design 4 distinct trading strategies with clear rules; all are paper-traded (no real orders). Research costs capped at $2.
- Data sources: general market knowledge; live price inputs will be substituted with placeholders if live data is not accessible due to API access limitations.

Important note: this document is for a one-week paper test; adjust as market moves. All strategies must be Kraken-compatible; no real orders will be placed in this phase.

Strategy 1 — AGGRESSIVE (Long-biased)
- Name and personality (1 sentence): "Blizzard Trigger" – a bold, momentum-driven storm chaser chasing breakouts in BTC/high-cap alts.
- Pairs to trade (Kraken offerings): BTC-USD, ETH-USD, ALT-USD pairs (e.g., DOGE-USD, SOL-USD, ADA-USD) depending on Kraken availability.
- Entry rules (exact conditions):
  - Timeframe: 1h to 4h
  - Trigger: price breaks above a recent 20-period high with close above; volume spike on Kraken data; RSI above 60 on 1h; debut pump continuation signal (single candle close above breakout threshold).
  - Confirmation: MACD widening bullish cross; order type: market/limit buy as price retests breakout.
- Exit rules (TP/SL; trailing if applicable):
  - TP: 1.5x to 2x initial risk (adaptive for volatility)
  - SL: 0.8x initial risk below breakout level; trailing stop 0.5x ATR(14) or 2x ATR in trailing mode
- Position sizing: 20% of $15 = $3 per trade max (but guard risk per trade)
- Leverage: 2x-5x (Kraken)
- Risk per trade: max loss $0.60 (assuming 20% of $3 risk per trade)
- Expected win rate and risk-reward: target ~60-65% win rate; RR 1.5-2.0
- Paper test plan (1 week): simulate 3-5 breakouts with conservative limits; track entry/exit quality, slippage, funding fees; log in memory file continued

Strategy 2 — AGGRESSIVE (Short-biased)
- Name and personality: "Viper Freeze" – sharp, opportunistic mean-reversion short bias against pump tails.
- Pairs to trade: BTC-USD, ETH-USD, ALT-USD offerings available on Kraken
- Entry rules (exact conditions):
  - Timeframe: 5m to 1h
  - Trigger: RSI > 70 with price failing to push beyond a known resistance; overextended pump fading; bearish candlestick pattern (engulfing/hammer opposite?)
  - Confirmation: price rejection at local top with negative MACD/RSI divergence
- Exit rules: TP: 0.8x to 1.2x initial risk; SL: 0.6x initial risk; quick exits if momentum shifts
- Position sizing: 15% of $15 = $2.25 per trade
- Leverage: 2x-3x
- Risk per trade: max loss $0.675
- Expected win rate and RR: target 40-55% win; RR 1.4-1.8
- Paper test plan: test 1-2 short squeeze/mean-reversion opportunities per day; record outcomes

Strategy 3 — SMART (Swing long)
- Name and personality: "Golden Compass" – patient, value-driven swing long, patient and measured.
- Pairs to trade: BTC-USD, ETH-USD (and other majors)
- Entry rules: (Daily timeframe)
  - Golden Pocket Fibonacci retracement zone 0.618-0.65 on daily pullbacks
  - Confirm with bullish engulfing or strong volume on daily candles
  - Use 1-2x leverage max; prefer no leverage if possible
- Exit rules: TP in 0.65-0.75 resistance zone; SL at 1x ATR below entry; trailing stop if price advances beyond resistance
- Position sizing: 50% of available capital = $7.50; but cap per trade to $5 to maintain guard rails
- Leverage: 1x-2x
- Risk per trade: max loss $0.75-
- Expected win rate and RR: RR 2.0+; win rate 55-60%
- Paper test plan: daily checks on daily closes, adjust stops and targets; track results weekly

Strategy 4 — SMART (Grid/DCA)
- Name and personality: "Scanner Grid" – disciplined, methodical, grid-based DCA with no leverage.
- Pairs to trade: BTC-USD, ETH-USD, major alt-USD pairs on Kraken
- Entry rules: set grid levels below current price; buy at fixed intervals (e.g., every 0.5% drop) with limited capital
- Exit rules: take-profit per grid level at 1.5-3%; dynamic grid expansion paused if volatility spikes
- Position sizing: allocate evenly across grid levels; max total $5 allocated across grid
- Leverage: 0x (no leverage)
- Risk per trade: vary by grid leg; cap maximum daily exposure at $2.50
- Expected win rate and RR: RR ~1.2-1.6 across legs; win rate depends on market direction
- Paper test plan: run grid on simulated dips for 1 week; track per-level performance; adjust spacing

Strategy comparison table
- Strategy | Personality | Pairs | Entry rules | Exit | Position sizing | Leverage | Risk per trade | Expected win rate / RR | Paper plan
- Blizzard Trigger | Aggressive (Long) | BTC-USD, ETH-USD, alt-USD | Breakout above 20-hr high; RSI>60; volume spike; break retest | TP 1.5x-2x risk; SL 0.8x risk; trailing 0.5x ATR | 20% of available ($3) | 2x-5x | ~$0.60 | 60-65% / 1.5-2.0 | 1-week breakout sampling
- Viper Freeze | Aggressive (Short) | BTC-USD, ETH-USD, alt-USD | RSI>70; local top rejection; bearish candlestick; momentum shift | TP 0.8x-1.2x; SL 0.6x | 15% ($2.25) | 2x-3x | ~$0.68 | 40-55% / 1.4-1.8 | 1-week mean-reversion sampling
- Golden Compass | Smart (Swing) | BTC-USD, ETH-USD | Daily GP retrace 0.618-0.65; bullish engulfing/volume | TP 0.65-0.75; SL 1x ATR; trailing | 50% ($7.50) | 1x-2x | ~$0.75 | 55-60% / ~2.0 | Daily checks
- Scanner Grid | Smart (Grid/DCA) | BTC-USD, ETH-USD | Fixed-interval grid dips; no leverage | TP per grid level 1.5-3% | Across grid levels; cap daily exposure $2.50 | 0x | Varies per leg | ~1.2-1.6 / ~1.2 | 1-week grid test

Recommendation – deployment priority
- Deploy Strategy 3 (Golden Compass) first: balanced risk, daily timeframe aligns with guard rails; builds a baseline win-rate with limited leverage; easier to monitor weekly; pairs on Kraken major markets.
- Follow with Strategy 4 (Scanner Grid) to test consistent, capital-efficient DCA with defined risk per grid; leverage-free, good for volatility handling.

1-Week paper testing schedule
- Day 1-2: calibrate GP retracement levels; finalize grid spacing; set alerts
- Day 3-4: run 2-3 swing entries; document outcomes
- Day 5-7: test grid spread; monitor performance; adjust risk caps and targets
- Daily tasks: log entries/exits; compute PnL; update memory file
- End of week: compile results; produce a KPI summary; prepare for next phase

Notes
- All values are illustrative; exact amounts may vary with Kraken instruments and feed.
- Keep detailed logs in this document and update with real if data becomes accessible.
