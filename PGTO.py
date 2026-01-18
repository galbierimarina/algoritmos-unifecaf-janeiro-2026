valor_total = float(input("digite o valor da compra: R$ "))

opcao_pagamento = input('''Selecione a forma de pagamento:
(B) - BOLETO
(DE) - DEBITO
(C) - CREDITO
(PIX) - PIX
(D) DINHEIRO
DIGITE A OPÇAO DESEJADA:''') .upper()



mostra = True

valor_pagar = 0

# BOLETO ou DINHEIRO = 15% OFF  DEBITO ou PIX = 10% OFF

if opcao_pagamento == 'B' or opcao_pagamento =='D':
    valor_pagar = valor_total * 0.85

elif opcao_pagamento == 'DE' or opcao_pagamento == 'PIX':
    valor_pagar = valor_total * 0.90

else:

    mostra = False
    
    parcelar = input("Deseja parcelar?  (S) SIM \ (N) NAO: ").upper()

    if parcelar == 'N':
        print(f'Valor a pagar R$ {valor_total}')
    
    else:
        n_parcela = int(input('Digite a quantidade de parcelas: '))

        valor_parcela = round (valor_total / n_parcela, 2)

        print (f'Valor da parcela R$ {valor_parcela} - Numero de parcelas {n_parcela} - Valor total R$ {valor_total}')
               
if mostra:
    print(f'Valor a pagar R$ {valor_pagar}')