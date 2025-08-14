
# Grandmaster Global Sweep Bot (Alpaca PAPER)

Swallows the entire US market in **two giant pulls** (1000 symbols each), ranks by **1-min momentum**, and enters **top movers** continuously — while **adapting scan speed** to avoid rate limits.

## Run
```
pip install -r requirements.txt
python bot.py
```
(Replit **Run** is already set to `python bot.py`.)

## Key settings (config.py)
- `UNIVERSE_MODE="AUTO"` — builds the symbol list from Alpaca (all active, tradable US equities).
- `SCAN_BATCH_SIZE=1000` — giant batch size per request.
- `BASE_SCAN_INTERVAL_SECONDS=2` with adaptive throttle to `MAX_SCAN_INTERVAL_SECONDS=10` on 429s.
- `MAX_OPEN_POSITIONS=15`, `TAKE_PER_SCAN=5`, `DOLLARS_PER_TRADE=75`.
- `FORCE_BUY_ON_FIRST_PASS=True` — shows immediate action.
- `TRAIL_PERCENT=3.0` and `TIME_EXIT_MINUTES=7` — time-based auto-exit enabled by default.
