from src.extract import extract_sales

caminho_dados = "data/raw/sales.csv"

vendas = extract_sales(caminho_dados)

print(f"A quantidade de extrações foi {len(vendas)}.")
print(f"O primeiro registro do arquivo é {vendas[0]}")
