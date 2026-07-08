dia_compra = int(input())
dia_venda = int(input())
valor_pago = int(input())
cotacao = 6
valor_venda = int(input())
if dia_compra > dia_venda:
    print("compra não efetuada")
elif valor_venda >= cotacao:
    print(valor_venda)
else:
    print("venda esse ativo outro dia")


    
   


