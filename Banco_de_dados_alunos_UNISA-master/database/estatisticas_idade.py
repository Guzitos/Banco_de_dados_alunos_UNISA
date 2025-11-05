import pandas as pd

# Caminho do arquivo Excel
file_path = "DadosUnisa.xlsx"  # coloque o arquivo na mesma pasta do script

# Ler o arquivo Excel
dados = pd.read_excel(file_path)

# Selecionar a coluna de idades
idades = dados["3) Idade"]

# Calcular média, mediana e moda
media = idades.mean()
mediana = idades.median()
moda = idades.mode()[0]

# Exibir os resultados no terminal
print("=== Estatísticas das Idades dos Alunos ===")
print(f"Média: {media:.2f} anos")
print(f"Mediana: {mediana:.0f} anos")
print(f"Moda: {moda} anos")
