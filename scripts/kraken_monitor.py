#!/usr/bin/env python3
"""
Kraken Order Monitor - runs on cron every 10 min
Checks open orders, fills, account status.
Returns JSON summary for the agent to act on.
"""

import hashlib, hmac, base64, time, urllib.request, urllib.parse, json
from pathlib import Path
from datetime import datetime, timezone

env = {}
for line in Path('/Users/nova/.openclaw/workspace/.env').read_text().strip().split('\n'):
    k, v = line.split('=', 1)
    env[k] = v

API_URL = "https://api.kraken.com"

def kraken_private(path, params=None):
    nonce = str(int(time.time() * 1000))
    data = {"nonce": nonce}
    if params: data.update(params)
    postdata = urllib.parse.urlencode(data)
    encoded = (nonce + postdata).encode()
    message = path.encode() + hashlib.sha256(encoded).digest()
    signature = hmac.new(base64.b64decode(env['KRAKEN_API_SECRET']), message, hashlib.sha512)
    sigdigest = base64.b64encode(signature.digest()).decode()
    req = urllib.request.Request(API_URL + path, data=postdata.encode(),
        headers={"API-Key": env['KRAKEN_API_KEY'], "API-Sign": sigdigest})
    return json.loads(urllib.request.urlopen(req).read())

def ticker(pair="XRPUSD"):
    url = f"{API_URL}/0/public/Ticker?pair={pair}"
    data = json.loads(urllib.request.urlopen(url).read())
    for key in data['result']:
        info = data['result'][key]
        return {
            'price': float(info['c'][0]),
            'high': float(info['h'][1]),
            'low': float(info['l'][1]),
            'volume': float(info['v'][1])
        }

def rsi_from_ohlc(pair="XRPUSD", interval=15, period=14):
    url = f"{API_URL}/0/public/OHLC?pair={pair}&interval={interval}"
    data = json.loads(urllib.request.urlopen(url).read())
    for key in data['result']:
        if key == 'last': continue
        closes = [float(c[4]) for c in data['result'][key]]
        if len(closes) < period + 1: return 50
        deltas = [closes[i] - closes[i-1] for i in range(1, len(closes))]
        gains = [max(d, 0) for d in deltas[-period:]]
        losses = [abs(min(d, 0)) for d in deltas[-period:]]
        avg_gain = sum(gains) / period
        avg_loss = sum(losses) / period
        if avg_loss == 0: return 100
        return round(100 - (100 / (1 + avg_gain/avg_loss)), 1)

now = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
print(f"=== Kraken Monitor {now} ===\n")

# Balances
bal = kraken_private("/0/private/Balance")
positions = {}
if not bal['error']:
    for asset, amt in bal['result'].items():
        f = float(amt)
        if f > 0:
            positions[asset] = f
    print(f"Balances: {positions}")

# Trade balance
tb = kraken_private("/0/private/TradeBalance", {"asset": "USD"})
if not tb['error']:
    t = tb['result']
    print(f"Equity: ${float(t['eb']):.2f} | Trade bal: ${float(t['tb']):.2f}")

# Open orders
orders = kraken_private("/0/private/OpenOrders")
if not orders['error']:
    open_orders = orders['result']['open']
    if open_orders:
        print(f"\n📋 Open orders: {len(open_orders)}")
        for oid, odata in open_orders.items():
            desc = odata['descr']
            print(f"  {oid}: {desc['order']}")
    else:
        print(f"\n📋 No open orders")

# XRP market data
xrp = ticker("XRPUSD")
rsi = rsi_from_ohlc("XRPUSD")
print(f"\n📊 XRP/USD: ${xrp['price']:.4f} | RSI: {rsi} | 24h: ${xrp['low']:.4f}-${xrp['high']:.4f}\n")

# Recent trades
trades = kraken_private("/0/private/TradesHistory")
if not trades['error']:
    recent = []
    for tid, tdata in trades['result']['trades'].items():
        ts = float(tdata['time'])
        if time.time() - ts < 3600:  # last hour
            recent.append(tdata)
    if recent:
        print(f"\n🕐 Trades (last hr): {len(recent)}")
        for t in recent:
            print(f"  {t['type']} {t['pair']} {t['vol']} @ ${t['price']} ({t['descr']['order']})")
