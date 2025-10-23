import requests

def get_eth_price():
    # استفاده از CoinGecko که رایگان و ساده است
    url = "https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        price = data["ethereum"]["usd"]
        print(f"💎 Current Ethereum Price: ${price}")
    except Exception as e:
        print("Error fetching ETH price:", e)

if __name__ == "__main__":
    get_eth_price()
