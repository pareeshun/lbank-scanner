import urllib.request
import json
from datetime import datetime

URL = "https://lbkperp.lbank.com/cfd/openApi/v1/pub/marketData?productGroup=SwapU"

try:
    with urllib.request.urlopen(URL, timeout=15) as response:
        data = json.loads(response.read().decode("utf-8"))

    print("LBank Futures Scanner")
    print("Time:", datetime.utcnow(), "UTC")
    print("Connection: OK")

    markets = data.get("data", data)

    if isinstance(markets, list):
        print("Markets found:", len(markets))

        for market in markets[:10]:
            symbol = market.get("symbol", "UNKNOWN")
            price = market.get("lastPrice", "N/A")
            print(symbol, "=>", price)
    else:
        print("Unexpected response:")
        print(data)

except Exception as e:
    print("Connection failed:", e)
