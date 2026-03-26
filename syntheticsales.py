from datetime import datetime
from collections import defaultdict

# Esta função mágica permite criar níveis infinitos sem dar KeyError
def tree():
    return defaultdict(tree)

def abrir_csv(caminho):
    # Inicializando com a fábrica de dicionários automática
    info = defaultdict(tree)
    prod = defaultdict(tree)
    cus = defaultdict(tree)

    with open(caminho) as csv:
        next(csv)
        for linha in csv:
            corta = linha.strip().split(",")
            
            # Extração de dados (Organizado para facilitar a leitura)
            data     = datetime.strptime(corta[1], "%Y-%m-%d")
            rep      = corta[2]
            region   = corta[3]
            product  = corta[6]
            cus_type = corta[9]
            pag_tipo = corta[11]
            channel  = corta[12]
            rep_reg  = corta[13]
            
            # Conversões Numéricas
            salesamt = float(corta[4])
            salesqtd = float(corta[5])
            unitcost = float(corta[7])
            unitprice = float(corta[8])
            disc     = float(corta[10])

            # Agora você pode alimentar direto, SEM nenhum "if"!
            # O Python cria os níveis automaticamente conforme você acessa
            info[data][rep][region] = [salesamt, salesqtd]
            
            prod[product][rep_reg] = [unitcost, unitprice, disc]
            
            cus[rep_reg][data][cus_type][pag_tipo][channel][product] = [salesamt, salesqtd, disc]

    return info, prod, cus

# Execução
caminho_csv = "info/synthetic_sales_data_400k.csv"
dados_info, dados_prod, dados_cus = abrir_csv(caminho_csv)

# Testando um acesso (Lembra da decomposição de tuplas/listas?)
print("Dados carregados com sucesso!")
print(dados_info)  # Exemplo: D
