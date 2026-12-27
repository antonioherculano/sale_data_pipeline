from src.extract import extract_sales
from src.transform import transform_sales

caminho_dados = "data/raw/sales.csv"
vendas_extraidas = extract_sales(caminho_dados)
vendas_transformadas = transform_sales(vendas_extraidas)
print(f"A quantidade de extrações foi {len(vendas_extraidas)}.")
print(f"O primeiro registro do arquivo é {vendas_extraidas[0]}")
print(f"Quando transformada a quantidade de extrações foi {len(vendas_transformadas)}.")
print(f"O primeiro registro do arquivo transformado é {vendas_transformadas[0]}")

