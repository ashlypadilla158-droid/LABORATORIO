nota=60

if 90 <= nota <= 100:
    print("Excelente")
elif 70 <= nota <= 89:
    print("Bueno")
elif 60 <= nota <= 69:
    print("Regular")
elif nota < 60:
    print("Reprobado")
else:
    print("Nota fuera de rango. Debe estar entre 0 y 100.")