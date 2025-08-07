from binance.client import Client
from config import API_KEY, API_SECRET
import time

client = Client(API_KEY, API_SECRET)

symbol = 'BTCUSDT'  # Puoi cambiarlo con ETHUSDT, SOLUSDT, ecc.
quantity = 0.001    # Quantità da acquistare/vendere

def get_price():
    ticker = client.get_symbol_ticker(symbol=symbol)
    return float(ticker['price'])

def buy(qty):
    print(f"[SIMULAZIONE] Comprare {qty} {symbol}")
    # Sblocca l'ordine reale togliendo il commento qui sotto:
    # client.order_market_buy(symbol=symbol, quantity=qty)

def sell(qty):
    print(f"[SIMULAZIONE] Vendere {qty} {symbol}")
    # Sblocca l'ordine reale togliendo il commento qui sotto:
    # client.order_market_sell(symbol=symbol, quantity=qty)

if __name__ == "__main__":
    last_price = get_price()
    print(f"Prezzo iniziale: {last_price}")

    while True:
        time.sleep(10)  # ogni 10 secondi
        current_price = get_price()
        print(f"Prezzo attuale: {current_price}")

        if current_price < last_price * 0.995:
            buy(quantity)
        elif current_price > last_price * 1.005:
            sell(quantity)

        last_price = current_price