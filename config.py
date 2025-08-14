
# ====== config.py ======
API_KEY = "PKXB8N50RX1YLX2N39AE"
API_SECRET = "3IGZrOtdWnuOCNGOVAYfGTCaccZh7h0tPDmNvFHq"

UNIVERSE_MODE = "AUTO"               # "AUTO" (pull from Alpaca) or "FILE"
UNIVERSE_FILE = "symbols_all.txt"    # only used if UNIVERSE_MODE="FILE"

SCAN_BATCH_SIZE = 1000               # giant pulls
BASE_SCAN_INTERVAL_SECONDS = 2       # adaptive delay baseline
MAX_SCAN_INTERVAL_SECONDS = 10       # adaptive ceiling
TAKE_PER_SCAN = 5
FORCE_BUY_ON_FIRST_PASS = True

MIN_PCT_UP_FROM_PREV_CLOSE = -5.0    # ultra-loose

DOLLARS_PER_TRADE = 75
MAX_OPEN_POSITIONS = 15

USE_EXTENDED_HOURS = True
LIMIT_SLIPPAGE_BPS = 15

TRAIL_PERCENT = 3.0
TIME_EXIT_MINUTES = 7

BROKER_BASE_URL = "https://paper-api.alpaca.markets"
DATA_BASE_URL = "https://data.alpaca.markets"
