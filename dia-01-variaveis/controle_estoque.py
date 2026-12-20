estoque_inicial = 150
estoque_final = 135

quantidade_vendas = estoque_inicial - estoque_final
total_estoque = estoque_inicial - quantidade_vendas

print(total_estoque)

estoque = 150
estoque_anterior = estoque

estoque = 135

vendas = estoque_anterior - estoque

print(f"No estoque tinhamos {estoque_anterior} vendemos {vendas} e estamos agora com {estoque}")
