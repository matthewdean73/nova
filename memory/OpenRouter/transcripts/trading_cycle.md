# Trading Cycle Log

## Timestamp: 2026-03-16 04:55 CDT

### Data sources / inputs
- Exchange data: Kraken public REST API (no auth)
  - Ticker: `https://api.kraken.com/0/public/Ticker?pair=XBTUSD,ETHUSD`
  - OHLC: `https://api.kraken.com/0/public/OHLC?pair=<pair>&interval=15`
- Instruments evaluated:
  - BTC/USD (`XXBTZUSD`)
  - ETH/USD (`XETHZUSD`)
- Lookback windows used (paper eval):
  - 15m candles: last 192 bars (~48h)
  - 20-bar hi/lo (proxy for “recent 20-period high/low”)
  - RSI(14) on 15m closes (proxy for 1h RSI mentioned in the original spec)
  - ATR(14) on 15m candles
  - Volume spike: last volume / avg volume of prior 20 bars

### Market snapshot (computed)
BTC (XXBTZUSD)
- Last close: **$73,286.30**
- RSI(14,15m): **39.21**
- 20-bar high / low: **74,235.60 / 72,884.40**
- ATR(14,15m): **208.19** (~**0.28%**)
- Vol spike vs prior-20 avg: **0.57×**

ETH (XETHZUSD)
- Last close: **$2,260.62**
- RSI(14,15m): **46.33**
- 20-bar high / low: **2,288.00 / 2,235.34**
- ATR(14,15m): **9.70** (~**0.43%**)
- Vol spike vs prior-20 avg: **0.64×**

---

## Strategy reviews (paper)

### 1) Blizzard Trigger (Aggressive long breakout)
**Rules (from strategy doc, approximated with available data):**
- Break above recent 20-bar high (15m proxy) + RSI > 60 + volume spike > 1.5×

**Outputs:**
- BTC: **NO TRADE** (close below 20-bar high; RSI<60; vol spike < 1)
- ETH: **NO TRADE** (close below 20-bar high; RSI<60; vol spike < 1)

**Simulated PnL:** $0.00 (no trade)

**Risk notes:**
- Momentum/breakout confirmation absent; avoid forcing entries.

---

### 2) Viper Freeze (Aggressive short mean-reversion)
**Rules (approximated):**
- RSI > 70 and near recent high (overextension)

**Outputs:**
- BTC: **NO TRADE** (RSI 39.2)
- ETH: **NO TRADE** (RSI 46.3)

**Simulated PnL:** $0.00 (no trade)

**Risk notes:**
- No overbought conditions; shorting here would be counter-spec and higher tail risk.

---

### 3) Golden Compass (Swing long / golden pocket)
**Rules:**
- Original: daily golden pocket 0.618–0.65 pullback + bullish confirmation.
- In this 15m cycle (since daily confirmation not evaluated intra-cycle): used a *proxy filter*:
  - Close > SMA(50,15m) AND RSI between 45–60 ⇒ long bias / “ok to stalk entries.”

**Outputs:**
- ETH: **LONG BIAS** (passes proxy filter)
- BTC: **NO SIGNAL** (RSI below proxy band)

**Paper trade plan (not filled; planning only):**
- ETH idea:
  - Entry reference: 2,260.62
  - Stop (0.5×ATR): 2,255.70
  - Target (1.5× risk): 2,267.83

**Simulated PnL:** $0.00
- Note: next 15m candle not yet closed at evaluation time; no fills / no forward return logged.

**Risk notes:**
- This is a proxy, not a full daily golden-pocket validation.
- Keep risk cap per strategy doc: max loss **$0.75**.

---

### 4) Scanner Grid (Grid/DCA)
**Rules:**
- Grid is “OK to deploy” when ATR% is meaningfully > 0.2% (enough movement).

**Outputs:**
- BTC: **GRID_OK** (ATR% ~0.28%)
- ETH: **GRID_OK** (ATR% ~0.43%)

**Simulated PnL:** $0.00 (grid not actively simulated per-level this cycle)

**Risk notes:**
- Enforce caps from strategy doc:
  - Max total allocated to grid: **$5**
  - Max daily exposure: **$2.50**
- Vol spike <1 suggests participation is light; widen spacing or reduce size.

---

## Discord recap
- Posted to Discord channel **#trading** (`channelId=1481668814214008965`) at 04:55 CDT.

## Known limitations / TODO
- Strategy spec calls for 1h–4h and daily confirmations; this cycle uses 15m proxies due to available data.
- No persistent “position state” across cycles yet (so PnL is logged as flat unless forward candles are available).
