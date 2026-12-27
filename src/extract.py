import csv
caminho = "/Users/antonio/Documents/sale_data_pipeline/data/raw/sales.csv"

def extract_sales(caminho):
    with open(caminho,"r",encoding="utf-8",newline="")as arquivo:
        reader = csv.DictReader(arquivo)
        return list(reader)

print(extract_sales("/Users/antonio/Documents/sale_data_pipeline/data/raw/sales.csv"))