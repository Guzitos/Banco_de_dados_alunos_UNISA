import pandas as pd

# Caminho do arquivo Excel
file_path = "DadosUnisa.xlsx"  # coloque o arquivo na mesma pasta do script

# Ler o arquivo Excel
dados = pd.read_excel(file_path)

# Selecionar a coluna de horas semanais
coluna_horas = "14) Quantas horas semanais são gastas com a utilização da tecnologia respondida no item 13 (item anterior)?"
horas = dados[coluna_horas]

# Calcular média e mediana
media = horas.mean()
mediana = horas.median()

# Exibir os resultados no terminal
print("=== Estatísticas das Horas Semanais com Tecnologia ===")
print(f"Média: {media:.2f} horas/semana")
print(f"Mediana: {mediana:.0f} horas/semana")
