def calcular_financas(renda_mensal: float, taxa_imposto: float, despesas: float, moeda: str) -> None:
    # 2. Fazer os cálculos
    salario_anual = renda_mensal * 12
    imposto_mensal = renda_mensal * (taxa_imposto / 100)
    imposto_anual = imposto_mensal * 12
    renda_liquida_mensal = renda_mensal - imposto_mensal
    renda_liquida_anual = salario_anual - imposto_anual

    # Novo cálculo – sobra mensal após despesas
    sobra_mensal = renda_liquida_mensal - despesas

    # 3. Exibir formato organizado ao usuário
    print('--------------------------------')
    print(f'Renda mensal: {moeda}{renda_mensal:,.2f}')
    print(f'Taxa de imposto: {taxa_imposto:,.0f}%')
    print(f'Imposto mensal: {moeda}{imposto_mensal:,.2f}')
    print(f'Renda líquida mensal: {moeda}{renda_liquida_mensal:,.2f}')
    print(f'Despesas mensais: {moeda}{despesas:,.2f}')
    print(f'Sobra mensal: {moeda}{sobra_mensal:,.2f}')
    print(f'Salário anual: {moeda}{salario_anual:,.2f}')
    print(f'Imposto anual pago: {moeda}{imposto_anual:,.2f}')
    print(f'Renda líquida anual: {moeda}{renda_liquida_anual:,.2f}')
    print('--------------------------------')


# 4. Função principal com tratamento seguro de erros
def main() -> None:
    while True:
        try:
            renda_mensal = float(input('Digite sua renda mensal: '))
            taxa_imposto = float(input('Digite sua taxa de imposto (%): '))
            despesas = float(input('Digite suas despesas mensais totais: '))
            break
        except ValueError:
            print("Entrada inválida! Por favor, digite apenas números.\n")

    calcular_financas(renda_mensal, taxa_imposto, despesas, moeda='KR')


# 5. Executar script
if __name__ == "__main__":
    main()


