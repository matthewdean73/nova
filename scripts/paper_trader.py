#!/usr/bin/env python3
"""
Paper Trading Simulator - Kraken
Uses free Kraken OHLCV data, zero API cost.
Simulates leveraged trades with configurable strategy params.
"""

import json
import urllib.request
import sys
from datetime import datetime, timezone

# === CONFIG ===
STARTING_CASH = 23.00
LEVERAGE = 3
FEE_RATE = 0.0026  # Kraken taker 0.26%
SL_PCT = 0.06  # 6% stop-loss
TP_PCT = 0.10  # 10% take-profit

def fetch_ohlc(pair="SPXUSD", interval=15):
    url = f"https://api.kraken.com/0/public/OHLC?pair={pair}&interval={interval}"
    resp = urllib.request.urlopen(url)
    data = json.loads(resp.read())
    for key in data['result']:
        if key != 'last':
            candles = data['result'][key]
            return [{
                'ts': int(c[0]), 'open': float(c[1]), 'high': float(c[2]),
                'low': float(c[3]), 'close': float(c[4]), 'volume': float(c[5])
            } for c in candles]
    return []

def rsi(closes, period=14):
    if len(closes) < period + 1: return 50
    deltas = [closes[i] - closes[i-1] for i in range(1, len(closes))]
    gains = [max(d, 0) for d in deltas[-period:]]
    losses = [abs(min(d, 0)) for d in deltas[-period:]]
    avg_gain = sum(gains) / period
    avg_loss = sum(losses) / period
    if avg_loss == 0: return 100
    return 100 - (100 / (1 + avg_gain/avg_loss))

def ma(closes, period):
    if len(closes) < period: return closes[-1] if closes else 0
    return sum(closes[-period:]) / period

def run_paper(pair, interval=15):
    candles = fetch_ohlc(pair, interval)
    if len(candles) < 50:
        print(f"Not enough data for {pair}")
        return

    cash = STARTING_CASH
    position = None
    trades = []
    equity = [cash]

    for i in range(25, len(candles)):
        c = candles[i]
        closes = [x['close'] for x in candles[:i+1]]
        price = c['close']
        high = c['high']
        low = c['low']
        r = rsi(closes)
        ma5 = ma(closes, 5)
        ma20 = ma(closes, 20)

        # === CHECK STOPS ===
        if position:
            if position['side'] == 'long':
                if low <= position['sl']:
                    pnl = (position['sl'] - position['entry']) * position['size'] * LEVERAGE
                    pnl -= position['sl'] * position['size'] * LEVERAGE * FEE_RATE
                    cash += pnl
                    trades.append({'t': 'SL', 's': 'long', 'e': position['entry'], 'x': position['sl'], 'pnl': pnl})
                    position = None
                elif high >= position['tp']:
                    pnl = (position['tp'] - position['entry']) * position['size'] * LEVERAGE
                    pnl -= position['tp'] * position['size'] * LEVERAGE * FEE_RATE
                    cash += pnl
                    trades.append({'t': 'TP', 's': 'long', 'e': position['entry'], 'x': position['tp'], 'pnl': pnl})
                    position = None
            else:  # short
                if high >= position['sl']:
                    pnl = (position['entry'] - position['sl']) * position['size'] * LEVERAGE
                    pnl -= position['sl'] * position['size'] * LEVERAGE * FEE_RATE
                    cash += pnl
                    trades.append({'t': 'SL', 's': 'short', 'e': position['entry'], 'x': position['sl'], 'pnl': pnl})
                    position = None
                elif low <= position['tp']:
                    pnl = (position['entry'] - position['tp']) * position['size'] * LEVERAGE
                    pnl -= position['tp'] * position['size'] * LEVERAGE * FEE_RATE
                    cash += pnl
                    trades.append({'t': 'TP', 's': 'short', 'e': position['entry'], 'x': position['tp'], 'pnl': pnl})
                    position = None

        # === ENTRY SIGNALS ===
        if not position and cash > 1:
            # LONG: RSI < 40 (oversold) AND price just crossed above MA5
            if r < 40 and price > ma5 and candles[i-1]['close'] <= ma(closes[:-1], 5):
                size = (cash * 0.95) / price
                fee = price * size * LEVERAGE * FEE_RATE
                position = {'entry': price, 'side': 'long', 'size': size,
                           'sl': price * (1 - SL_PCT), 'tp': price * (1 + TP_PCT)}
                cash -= fee
                trades.append({'t': 'BUY', 's': 'long', 'p': price, 'rsi': r})
            # SHORT: RSI > 65 (overbought) AND price just crossed below MA5
            elif r > 65 and price < ma5 and candles[i-1]['close'] >= ma(closes[:-1], 5):
                size = (cash * 0.95) / price
                fee = price * size * LEVERAGE * FEE_RATE
                position = {'entry': price, 'side': 'short', 'size': size,
                           'sl': price * (1 + SL_PCT), 'tp': price * (1 - TP_PCT)}
                cash -= fee
                trades.append({'t': 'SELL', 's': 'short', 'p': price, 'rsi': r})
            # MOMENTUM LONG: MA5 just crossed above MA20
            elif ma5 > ma20 and ma(closes[:-1], 5) <= ma(closes[:-1], 20):
                size = (cash * 0.95) / price
                fee = price * size * LEVERAGE * FEE_RATE
                position = {'entry': price, 'side': 'long', 'size': size,
                           'sl': price * (1 - SL_PCT), 'tp': price * (1 + TP_PCT)}
                cash -= fee
                trades.append({'t': 'BUY', 's': 'long', 'p': price, 'rsi': r, 'note': 'MA cross'})
            # MOMENTUM SHORT: MA5 just crossed below MA20
            elif ma5 < ma20 and ma(closes[:-1], 5) >= ma(closes[:-1], 20):
                size = (cash * 0.95) / price
                fee = price * size * LEVERAGE * FEE_RATE
                position = {'entry': price, 'side': 'short', 'size': size,
                           'sl': price * (1 + SL_PCT), 'tp': price * (1 - TP_PCT)}
                cash -= fee
                trades.append({'t': 'SELL', 's': 'short', 'p': price, 'rsi': r, 'note': 'MA cross'})

        # Track equity
        if position:
            if position['side'] == 'long':
                unreal = (price - position['entry']) * position['size'] * LEVERAGE
            else:
                unreal = (position['entry'] - price) * position['size'] * LEVERAGE
            equity.append(cash + unreal)
        else:
            equity.append(cash)

    # Close open position at last price
    if position:
        price = candles[-1]['close']
        if position['side'] == 'long':
            pnl = (price - position['entry']) * position['size'] * LEVERAGE
        else:
            pnl = (position['entry'] - price) * position['size'] * LEVERAGE
        pnl -= price * position['size'] * LEVERAGE * FEE_RATE
        cash += pnl
        trades.append({'t': 'CLOSE', 's': position['side'], 'e': position['entry'], 'x': price, 'pnl': pnl})

    # === RESULTS ===
    total = cash - STARTING_CASH
    pct = (total / STARTING_CASH) * 100
    closed = [t for t in trades if t['t'] in ('SL','TP','CLOSE')]
    wins = [t for t in closed if t.get('pnl', 0) > 0]
    losses = [t for t in closed if t.get('pnl', 0) < 0]

    print(f"\n{'='*55}")
    print(f"  {pair} | {LEVERAGE}x leverage | {interval}min candles")
    print(f"  Strategy: RSI + MA Cross + Momentum")
    print(f"  SL: {SL_PCT*100}% | TP: {TP_PCT*100}% | Fee: {FEE_RATE*100}%")
    print(f"{'='*55}")
    print(f"  ${STARTING_CASH:.2f} → ${cash:.2f}  ({pct:+.1f}%)")
    print(f"  Trades: {len(closed)} ({len(wins)}W / {len(losses)}L)", end="")
    if wins or losses:
        print(f" | Win rate: {len(wins)/(len(wins)+len(losses))*100:.0f}%")
    else:
        print()
    if wins:
        print(f"  Avg win:  ${sum(t['pnl'] for t in wins)/len(wins):+.2f}")
    if losses:
        print(f"  Avg loss: ${sum(t['pnl'] for t in losses)/len(losses):+.2f}")
    print(f"  Peak: ${max(equity):.2f} | Low: ${min(equity):.2f}")
    print(f"  Current price: ${candles[-1]['close']:.8f}")

    if trades:
        print(f"\n  --- TRADES ---")
        for t in trades:
            if t['t'] in ('BUY', 'SELL'):
                note = f" ({t.get('note','')})" if t.get('note') else ""
                emoji = '🟢' if t['s'] == 'long' else '🔴'
                print(f"  {emoji} {t['t']} @ ${t['p']:.8f} RSI:{t['rsi']:.0f}{note}")
            else:
                emoji = '✅' if t.get('pnl', 0) > 0 else '❌'
                print(f"  {emoji} {t['t']} {t['s']} ${t['e']:.8f}→${t['x']:.8f} PnL:${t.get('pnl',0):+.2f}")

    return cash, trades

if __name__ == "__main__":
    pair = sys.argv[1] if len(sys.argv) > 1 else "SPXUSD"
    interval = int(sys.argv[2]) if len(sys.argv) > 2 else 15
    run_paper(pair, interval)
