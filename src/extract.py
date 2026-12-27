import csv

def extract_sales(caminho):
    with open(caminho,"r",encoding="utf-8",newline="")as arquivo:
        reader = csv.DictReader(arquivo)
        return list(reader)
