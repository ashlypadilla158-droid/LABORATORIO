total=50

if total > 1000:
    descuento = total * 0.20
elif 500 <= total <= 1000:
    descuento = total * 0.10
else:
    descuento = 30

print(f"Descuento aplicado: {descuento:.2f}")
print(f"Total a pagar: {total :.2f}")

