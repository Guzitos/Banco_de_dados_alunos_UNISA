from openpyxl import load_workbook

arquivo = load_workbook('DadosUnisa.xlsx')
aba_atual = arquivo.active

print("Procurando cabeçalho na linha 2...")
for celula in aba_atual["B2:G2"][0]:

    # Agora 'celula' é o objeto <Cell B2>, depois <Cell C2>, etc.
    print(f"Verificando Célula {celula.coordinate}: Valor = {celula.value}")

    if celula.value == "1) Qual o seu curso?":
        print("\nValor encontrado com sucesso")


        linha_cabecalho = celula.row
        coluna_cabecalho = celula.column

        print(f"O cabeçalho está na Linha: {linha_cabecalho} e Coluna: {coluna_cabecalho}")

        #imprimi o valor da célula abaixo dela (na linha 3):
        valor_abaixo = aba_atual.cell(row=linha_cabecalho + 1, column=coluna_cabecalho).value
        print(f"O primeiro dado dessa coluna é: {valor_abaixo}")

        # Para o loop assim que encontrar
        break