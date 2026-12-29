import yfinance as yf
import pandas as pd

# Baixa PETR4 de 2020 até hoje
print("Baixando PETR4...")
df = yf.download("PETR4.SA", start="2020-01-01", auto_adjust=False)

# Salva o arquivo
df.to_csv("data/petr4.csv")
print("Pronto! Salvo em data/petr4.csv")
print(df.tail())
