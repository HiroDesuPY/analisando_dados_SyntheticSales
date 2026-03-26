from utilitário import abridor as ab
from utilitário import filtratracao as f
import pandas as pd


tabela = ab.abrir("info/sales.csv")
tabelafiltro = f.filtro(tabela,"Product_ID","Quantity_Sold","Product_Category")

print (tabelafiltro)

