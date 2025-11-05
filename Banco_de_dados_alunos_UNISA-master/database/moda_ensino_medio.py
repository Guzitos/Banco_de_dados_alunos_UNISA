import pandas as pd

# Caminho do arquivo Excel
file_path = "DadosUnisa.xlsx"  # coloque o arquivo na mesma pasta do script

# Ler o arquivo Excel
dados = pd.read_excel(file_path)

# Selecionar a coluna do ano de conclusão do ensino médio
coluna_ano = "5) Qual o ano de conclusão do ensino médio?"
anos = dados[coluna_ano]

# Calcular a moda
moda = anos.mode()[0]

# Exibir o resultado no terminal
print("=== Moda do Ano de Conclusão do Ensino Médio ===")
print(f"Moda: {moda}")
