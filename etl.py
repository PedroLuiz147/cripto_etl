import requests as r
import pandas as pd
import sqlite3
from datetime import datetime 


## Extração de dados da API do CoinGecko
response = r.get('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd,brl').json()

coins = []
timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

for coin, price in response.items():
    coins.append({
        'coin': coin,
        'price[usd]': price['usd'],
        'price[brl]': price['brl'],
        'timestamp': timestamp
    })

coins_df = pd.DataFrame(coins)


## Transformação de dados

coins_df[['price[usd]', 'price[brl]']] = coins_df[['price[usd]', 'price[brl]']].round(2)
 
coins_df['tier'] = coins_df['price[usd]'].apply(lambda x: 'alto' if x > 1000 else 'medio' if x > 100 else 'baixo')

## Carregamento de dados
conn = sqlite3.connect('data/crypto.db')
coins_df.to_sql('coins', conn, index=False, if_exists='append')
conn.close()

print(coins_df[coins_df['tier'] == 'alto'])