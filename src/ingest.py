import os
import os
import requests
import pandas as pd

def fetch_live_market_data():
    print("Connecting to live Binance Crypto API for real-time data...")
    url = "https://api.binance.com/api/v3/ticker/24hr"
    response = requests.get(url, timeout=15)
    
    if response.status_code != 200:
        raise RuntimeError(f"API Connection Failed: Status Code {response.status_code}")
        
    raw_data = response.json()
    
    processed_records = []
    # Taking active trading pairs for real data
    for i, item in enumerate(raw_data[:200]):
        volume = float(item.get('volume', 0))
        price_change = float(item.get('priceChangePercent', 0))
        trade_count = float(item.get('count', 0))
        
        # Target variable: Market Trend (1 for Up trend, 0 for Down trend)
        target_trend = 1 if price_change > 0 else 0
        
        processed_records.append({
            'market_index_id': int(70145793 + i), # Personalized with SAP ID
            'volume_indicator': volume,
            'volatility_index': abs(price_change),
            'liquidity_score': trade_count,
            'market_trend_direction': target_trend
        })
        
    df = pd.DataFrame(processed_records)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/realtime_market_data.csv', index=False)
    print(f"Successfully ingested {len(df)} live production records into data/realtime_market_data.csv")

if __name__ == "__main__":
    fetch_live_market_data()
