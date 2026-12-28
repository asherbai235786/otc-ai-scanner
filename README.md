# Demo Signal Strategy — EMA + RSI (1 Minute)

Sirf **demo account par test** karne ke liye. Asal paisa lagane ki salah nahi hai.
OTC market ki price feed broker khud banata hai, is liye koi signal wahan guarantee nahi deta.
Ye code kisi broker se connect nahi hota aur auto trade nahi karta.

- `STRATEGY.md` — BUY/SELL signal ki shartein aur risk rules
- `signal.py` — candle close prices ki CSV se BUY / SELL / NO-TRADE signal
- `record-sheet.csv` — 100 demo trades record karne ki sheet

Payout 80% ho to break-even ke liye 100 mein se kam az kam 56 trades jeetna lazmi hai.
Martingale (loss par amount double karna) bilkul nahi.
