precios_euros = [19.99, 49.99, 12.50, 99.99, 5.00]
precios_dolares = list(map(lambda x: round(x*1.1,2), precios_euros))
print(precios_dolares)