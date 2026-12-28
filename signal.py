"""Demo signal calculator v2 — confluence scoring.

Har pair par chalta hai (BTC, Forex, OTC — jo bhi candle data do),
30 second ya 1 minute candles, farq sirf data ka hai.
Indicators: EMA 9/21, MACD, RSI 14, Stochastic, Bollinger Bands,
support/resistance, candle pattern. Har indicator vote deta hai;
signal sirf tab jab zyada tar aik hi taraf hon, warna NO-TRADE.

FULL ACCURACY mumkin nahi — koi indicator mustaqbil nahi dekhta,
sab pichli price se bante hain. OTC feed broker khud banata hai.
Sirf demo test ke liye. Broker se connect nahi hota, auto trade nahi.
"""
import csv, sys

def ema(v, p):
    k = 2/(p+1); out=[v[0]]
    for x in v[1:]: out.append(x*k + out[-1]*(1-k))
    return out

def rsi(v, p=14):
    g=[max(v[i]-v[i-1],0) for i in range(1,len(v))]
    l=[max(v[i-1]-v[i],0) for i in range(1,len(v))]
    if len(g)<p: return 50.0
    ag, al = sum(g[-p:])/p, sum(l[-p:])/p
    return 100.0 if al==0 else 100-100/(1+ag/al)

def macd(v):
    fast, slow = ema(v,12), ema(v,26)
    line=[f-s for f,s in zip(fast,slow)]
    sig=ema(line,9)
    return line[-1]-sig[-1]  # histogram

def stochastic(highs, lows, closes, p=14):
    hh, ll = max(highs[-p:]), min(lows[-p:])
    return 50.0 if hh==ll else 100*(closes[-1]-ll)/(hh-ll)

def bollinger(v, p=20):
    m=sum(v[-p:])/p
    sd=(sum((x-m)**2 for x in v[-p:])/p)**0.5
    return m-2*sd, m, m+2*sd

def analyze(candles):
    """candles: list of dict open/high/low/close (close lazmi, baqi optional)"""
    closes=[c["close"] for c in candles]
    highs=[c.get("high",c["close"]) for c in candles]
    lows=[c.get("low",c["close"]) for c in candles]
    opens=[c.get("open",c["close"]) for c in candles]
    if len(closes)<35:
        return "NO-TRADE (kam az kam 35 candles chahiye)", 0, []
    votes=[]  # (naam, +1 buy / -1 sell / 0)
    e9,e21=ema(closes,9),ema(closes,21)
    crosses=sum(1 for i in range(-10,0) if (e9[i]-e21[i])*(e9[i-1]-e21[i-1])<0)
    if crosses>=3:
        return "NO-TRADE (sideways market — EMA baar baar cross)", 0, [("Trend",0)]
    votes.append(("EMA trend", 1 if e9[-1]>e21[-1] else -1))
    votes.append(("MACD", 1 if macd(closes)>0 else -1))
    r=rsi(closes)
    votes.append(("RSI", 1 if 50<r<70 else -1 if 30<r<50 else 0))
    s=stochastic(highs,lows,closes)
    votes.append(("Stochastic", 1 if 50<s<80 else -1 if 20<s<50 else 0))
    lo,mid,hi=bollinger(closes)
    votes.append(("Bollinger", 1 if mid<closes[-1]<hi else -1 if lo<closes[-1]<mid else 0))
    # support / resistance (pichli 20 candles)
    sup,res=min(lows[-21:-1]),max(highs[-21:-1])
    near_sup = closes[-1] <= sup + (res-sup)*0.1
    near_res = closes[-1] >= res - (res-sup)*0.1
    votes.append(("Support/Resistance", 1 if near_sup else -1 if near_res else 0))
    # candle pattern: engulfing / pin bar
    body, prev = closes[-1]-opens[-1], closes[-2]-opens[-2]
    if body>0 and prev<0 and closes[-1]>opens[-2]: votes.append(("Candle pattern",1))
    elif body<0 and prev>0 and closes[-1]<opens[-2]: votes.append(("Candle pattern",-1))
    else: votes.append(("Candle pattern", 1 if body>0 else -1 if body<0 else 0))
    score=sum(v for _,v in votes)
    detail=", ".join(f"{n}:{'BUY' if v>0 else 'SELL' if v<0 else '-'}" for n,v in votes)
    if score>=4: return f"BUY signal (score {score}/7) — {detail}", score, votes
    if score<=-4: return f"SELL signal (score {score}/7) — {detail}", score, votes
    return f"NO-TRADE (indicators aik taraf nahi, score {score}/7) — {detail}", score, votes

if __name__=="__main__":
    path=sys.argv[1] if len(sys.argv)>1 else "candles.csv"
    with open(path) as f:
        rows=[{k:float(v) for k,v in r.items() if v} for r in csv.DictReader(f)]
    print(analyze(rows)[0])
    print("Note: full accuracy mumkin nahi. Sirf demo par test karo, 100 trades record karo.")
