def calcular_subtotal(total_paginas, precio_pagina):
    return total_paginas * precio_pagina


paquetes = ["Apuntes", "Guía de ejercicios", "Material de consulta"]

PRECIO_PAGINA = 2
PORCENTAJE_DESCUENTO = 0.10

total_paginas = 0
cantidad_paquetes_aceptados = 0

for indice in range(len(paquetes)):
    print(f'Paquete actual {paquetes[indice]}')

    try:
        paginas = int(input("Cantidad de páginas (1 a 50): "))
    except ValueError:
        print("Error: debes escribir un número entero. Paquete omitido.")
        continue

    if paginas < 1 or paginas > 50:
        print("Error: la cantidad de páginas debe estar entre 1 y 50. Paquete omitido.")
        continue
    
    total_paginas += paginas
    cantidad_paquetes_aceptados += 1


subtotal = calcular_subtotal(total_paginas, PRECIO_PAGINA)
descuento = 0

if total_paginas > 100:
    descuento = subtotal * PORCENTAJE_DESCUENTO

total_a_pagar = subtotal - descuento


print("\n--- RESUMEN DEL PEDIDO ---")
if cantidad_paquetes_aceptados == 0:
    print("No se aceptó ningún paquete.")

print(f"Paquetes aceptados: {cantidad_paquetes_aceptados}")
print(f"Total de páginas: {total_paginas}")
print(f"Subtotal: ${subtotal}")
print(f"Descuento: ${descuento}")
print(f"Total a pagar: ${total_a_pagar}")