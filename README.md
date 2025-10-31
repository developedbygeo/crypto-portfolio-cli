# Crypto Portfolio CLI (Python)

### Specs

External api: Binance


### Examples 

1. Get price: ```python ./src/main.py price --coin-id bitcoin --currency usd```

2. Adding investments:

``python ./src/main.py add --coin bitcoin --amount 0.5
``

``python # Buy bitcoin at a specific price (historical transaction)
python ./src/main.py add --coin bitcoin --amount 0.5 --price 45000``

``python ./src/main.py add --coin ethereum --amount 2.0 --currency usd
``

``# Sell bitcoin at a specific price
python ./src/main.py add --coin bitcoin --amount 0.3 --price 48000 --sell``

``python ./src/main.py add --coin bitcoin --amount 0.1 --price 42000 --currency eur
``

``python ./src/main.py add --coin ethereum --amount 1.5 --price 2800 --currency eur --sell
``