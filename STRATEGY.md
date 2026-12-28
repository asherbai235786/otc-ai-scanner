# Pocket Option — Demo Signal Strategy (1 Minute)

**Sirf DEMO account par test karna hai. Asal paisa nahi lagana jab tak 100 demo trades ka record saamne na ho.**
OTC feed broker khud banata hai, is liye koi signal guarantee nahi deta. Ye seekhne/test karne ke liye hai, profit ka waada nahi.

## Chart setup
- Timeframe: 1 minute, expiry: 1 minute
- Indicator 1: EMA 9
- Indicator 2: EMA 21
- Indicator 3: RSI 14 (levels 30 / 50 / 70)

## BUY (CALL) signal — teeno shartein aik sath hon
1. EMA 9, EMA 21 ke UPER ho (uptrend)
2. Price neeche aa kar EMA 9/21 ko touch kare aur phir uper wali candle band ho (pullback khatam)
3. RSI 50 ke uper ho, lekin 70 ke uper na ho (overbought mein buy nahi)
→ Agli candle ke start par BUY, expiry 1 minute.

## SELL (PUT) signal — teeno shartein aik sath hon
1. EMA 9, EMA 21 ke NEECHE ho (downtrend)
2. Price uper ja kar EMA 9/21 ko touch kare aur phir neeche wali candle band ho
3. RSI 50 ke neeche ho, lekin 30 ke neeche na ho (oversold mein sell nahi)
→ Agli candle ke start par SELL, expiry 1 minute.

## Trade NAHI leni jab
- EMA 9 aur 21 baar baar cross kar rahe hon (sideways market) — sab se zyada loss yahin hota hai
- Bari lambi candle ke foran baad (price thak chuki hoti hai)
- RSI 70 ke uper buy / 30 ke neeche sell
- Sirf "lag raha hai uper jayega" par — teeno shartein lazmi hain

## Risk rules (lazmi)
- Har trade: demo balance ka sirf 1%
- Martingale BILKUL nahi (loss ke baad amount double karna account khatam karta hai)
- Lagatar 2 loss = us din ruk jao
- Din mein zyada se zyada 10 trades
- Payout 80% ho to break-even ke liye 100 mein se kam az kam 56 jeetna lazmi hai

## Test ka tareeqa
1. Demo par 100 trades isi strategy se lo, har trade record sheet mein likho
2. 100 ke baad ginno: kitni jeeti, kitni haari
3. Agar jeet 56 se kam hai to strategy OTC par kaam nahi kar rahi — asal paisa lagana nuqsan hai
4. Result mujhe bhejo, phir mil kar dekhenge kahan galti hui
