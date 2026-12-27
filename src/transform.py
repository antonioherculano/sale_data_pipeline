from decimal import Decimal, InvalidOperation
from datetime import datetime

def transform_sales(lista):
    formatos = ["%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"]
    dados_limpos = []
    for linha in lista:
        linha = linha.copy()
        linha["product"] = linha["product"].strip().capitalize()
        if linha["product"] == "":
            continue
        try:
            linha["quantity"] = int(linha["quantity"])
        except ValueError:
            continue
        if linha["quantity"] <= 0:
            continue
        try:
            linha["unit_price"] = linha["unit_price"].replace(",",".")
            linha["unit_price"] = Decimal(linha["unit_price"])
        except (ValueError,InvalidOperation):
            continue
        if linha["unit_price"] <= 0:
            continue
        
        data_convertida = None
        for i in formatos:
            try:
                linha["date"] = datetime.strptime(linha["date"],i)
                data_convertida = linha["date"]
                break
            except ValueError:
                continue
        if data_convertida is None:
            continue
        else:
            linha["date"] = data_convertida.strftime("%Y-%m-%d")
        dados_limpos.append(linha)
    return dados_limpos

