# ETL de Preços de Criptomoedas

Projeto simples de ETL (Extract, Transform, Load) que consulta preços de criptomoedas em tempo real através da API pública da CoinGecko, utilizando Python.

## Como rodar

1. Clone o repositório:
```bash
   git clone <url-do-repositorio>
   cd <nome-da-pasta>
```

2. Crie e ative um ambiente virtual:
```bash
   python3 -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. Instale as dependências:x
```bash
   pip install -r requirements.txt
```

4. Execute o script:
```bash
   python etl.py
```

## Sobre os dados

Os preços são obtidos via API gratuita da CoinGecko (sem necessidade de API key), para as moedas Bitcoin, Ethereum e Solana, em USD e BRL.

## Pipeline

**Extract:** o script faz uma requisição à API da CoinGecko, retornando um dicionário com os preços das moedas. Um laço `for` itera sobre essa resposta, extraindo nome e preço de cada moeda e organizando os dados em uma lista de dicionários, posteriormente convertida em um DataFrame do Pandas.

**Transform:** os preços são arredondados para 2 casas decimais, e uma nova coluna (`tier`) classifica cada moeda como "alto", "médio" ou "baixo", com base no valor em USD.

**Load:** os dados transformados são armazenados em um banco SQLite (`data/crypto.db`), permitindo consultas via SQL e integração com ferramentas de análise compatíveis com SGBDs.

## Possíveis melhorias futuras

- Adicionar mais criptomoedas à extração (atualmente limitado a Bitcoin, Ethereum e Solana)
- Criar um app com Streamlit para visualização e análise interativa dos dados armazenados
- Automatizar a execução do script periodicamente (ex: cron job ou agendador)
- Adicionar tratamento de erros para falhas na requisição da API
- Criar testes automatizados para validar as transformações dos dados
- Versionar o histórico de preços ao invés de sobrescrever, permitindo análises de tendência ao longo do tempo