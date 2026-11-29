# Trade Direction Predictor v2

## What's new
- Technical analysis: EMA20/EMA50, RSI14, MACD and ATR14.
- News + technical combined signal.
- Manual headline sentiment scoring with importance weighting.
- Gold news-bias inversion as a simplified macro heuristic.
- Scalping and intraday timeframes.
- ATR reference stop/target estimates.
- Local signal history.
- Signals only: no broker connection and no trade execution.

## Important limitations
This version does **not** fetch live headlines or an economic calendar automatically. It provides calendar links and a manual headline box. The sentiment function is a transparent keyword heuristic, not AI/NLP; it can misunderstand context and must not be treated as a trading recommendation. The combined score is not a probability or verified edge. News interpretation depends on actual vs forecast, revisions, yields, expectations, positioning, and other simultaneous events. Do not use the signal to trade a live account without independent validation.

## 1. Market data
1. Create a Twelve Data account: https://twelvedata.com/
2. Copy the API key from your dashboard.
3. Open `index.html` in Chrome or publish it with GitHub Pages.
4. Enter the key, symbol (for example XAU/USD, EUR/USD, BTC/USD or AAPL), and timeframe.
5. Press Analyze chart.

Twelve Data symbol, exchange, delay and interval coverage depend on your plan. The app requests 180 candles for one selected interval per analysis.

## 2. News workflow
1. Open a calendar link in the app (Forex Factory, Trading Economics) or use official release sources such as Federal Reserve and BLS.
2. Check the event, timestamp/timezone, previous, forecast, actual and revisions.
3. Paste a concise headline/release summary into the news box.
4. Choose the affected asset and event importance.
5. Press Assess news impact.
6. Run Analyze chart to refresh the combined signal.

Do not paste rumors or unverified social-media claims. The keyword scoring only demonstrates the pipeline; it does not understand full context or whether a release beat expectations. For USD releases, the simple XAU/USD inversion is only a rough starting assumption, not a reliable rule.

## 3. Publish on GitHub Pages
1. Create/open a GitHub repository.
2. Upload `index.html` to the repository root and commit.
3. Open Settings → Pages.
4. Choose Deploy from a branch → `main` → `/(root)` → Save.
5. Open the generated Pages URL on Android and laptop.

## 4. Next production stage
To add genuine automated news ingestion and stronger sentiment:
- Use a server-side backend (not a public browser key) to fetch a licensed economic calendar/news API.
- Normalize event time to UTC and user's/broker timezone.
- Parse actual vs consensus, previous revisions, affected currencies and surprise magnitude.
- Use a proper NLP model or vetted sentiment provider with source links and confidence/uncertainty.
- Add event blackout windows and stale-news checks.
- Store timestamped signals and evaluate forward returns, expectancy, max drawdown and out-of-sample results.
- Keep human approval and signal-only mode.

Never embed paid news API secrets in GitHub Pages JavaScript. Browser code is public.
