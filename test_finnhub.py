import finnhub

# Use your real key here temporarily
api_key = "d443qi1r01qge0d0c8l0d443qi1r01qge0d0c8lg"  # ← replace with YOUR real key
client = finnhub.Client(api_key=api_key)

# Test with USD/INR (free tier supported)
try:
    data = client.forex_candles("OANDA:USDINR", "D", 1700000000, 1710000000)
    if data.get("s") == "ok":
        print("✅ SUCCESS! Finnhub key is working.")
        print("Sample close price:", data["c"][0] if data["c"] else "N/A")
    else:
        print("❌ Data error:", data)
except Exception as e:
    print("❌ API error:", e)