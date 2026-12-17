#Presentación del sistema 
print("Bienbenido a StockPy")
print("Sistema de inventarios y ventas")
print("Versión 0.1")
print("\n")

#Variables y tipos de datos
codigo  = input("Código del producto: ")
nombre = input("Nombre del producto: ")#input solicita información al usuario
categoria = input("Categoría del producto: ")
proveedor = input("Nombre de la empresa que lo surte:")
precio = float(input("Precio de venta: $"))

while precio < 0:
    print("Error: El precio no puede ser negativo")
    precio = float(input("Introduce nuevamente el precio: $"))

costo = float(input("Precio de compra: $"))

while costo < 0:
    print("Error: El costo no puede ser negativo")
    costo = float(input("Introduce nuevamente el costo: $"))

cantidad = int(input("Cantidad de productos: "))

while cantidad < 0:
    print("Error: La cantidad no puede ser negativa")
    cantidad = int(input("Introduce nuevamente la cantidad: "))

if cantidad > 0:
    disponible = True
else:
    disponible = False    

aplicar_descuento = input("¿Deseas aplicar un descuento? (si/no): ")

while aplicar_descuento != "si" and aplicar_descuento != "no":
     print("Error: Debes responder si o no")
     aplicar_descuento = input("¿Deseas aplicar un descuento? (si/no): ")

if aplicar_descuento == "si":
    descuento = float(input("Porcentaje de descuento: ")) / 100
else:
    descuento = 0

while descuento < 0 or descuento > 1:
    print("Error: El descuento debe estar entre 0 y 100%")
    descuento = float(input("Introduce nuevamente el descuento: ")) / 100 

#operaciones aritmeticas
total = precio*cantidad
inversion = costo * cantidad
ganancia_unitaria = precio - costo
ganancia_total = ganancia_unitaria * cantidad
precio_descuento = precio - (precio * descuento)
ganancia_con_descuento = precio_descuento - costo
total_con_descuento = precio_descuento * cantidad
ganancia_total_descuento = ganancia_con_descuento * cantidad

#Mostrar infomación del producto
print("\n========== RESUMEN DEL PRODUCTO ==========")
print("Código:", codigo)
print("Producto:", nombre)
print("Categoría:", categoria)
print("Proveedor:", proveedor)
print(f"Precio: ${precio:.2f}")
print("Existencias:", cantidad)

if disponible == True:
    print("Estado: Producto desponible")
else:
    print("Estado: Producto agotado")

print("\n")
print(f"Valor total del inventario= ${total:.2f}")
print(f"Inversión total: ${inversion:.2f}")
print(f"Ganancia unitaria: ${ganancia_unitaria:.2f}")
print(f"Ganancia total: ${ganancia_total:.2f}")
print(f"Precio con descuento: ${precio_descuento:.2f}")
print(f"Ganancia unitaria con descuento: ${ganancia_con_descuento:.2f}")
print(f"Ingresos totales con descuento: ${total_con_descuento:.2f}")
print(f"Ganacia total con descuento: ${ganancia_total_descuento:.2f}")

#Alerta de inventario
if cantidad == 0:
    print("Estado del inventario: Agotado")
elif cantidad < 5:
    print("Estado del inventario: Bajo")
elif cantidad <= 15:
    print("Estado del inventario: Suficiente")
else:
    print("Estado del inventario: Abundante")

#Clasificación de ganancias
if ganancia_unitaria > 0:
    print("Estado financiero: Existe una ganancia")
elif ganancia_unitaria == 0:
    print("Estado financiero: No hay ganancia ni pérdida")
else:
    print("Estado financiero: Existe una pérdida ")