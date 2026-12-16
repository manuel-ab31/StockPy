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
costo = float(input("Precio de compra: $"))
cantidad = int(input("Cantidad de productos: "))

if cantidad > 0:
    disponible = True
else:
    disponible = False    

aplicar_descuento = input("¿Deseas aplicar un descuento? (si/no): ")

if aplicar_descuento == "si":
    descuento = float(input("Porcentaje de descuento: ")) / 100
else:
    descuento = 0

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
if cantidad < 5:
    print("Alerta: Inventario bajo")
else:
    print("Nivel de inventario: Suficiente")

if ganancia_unitaria >= 0:
    print("Estado financiero: Sin pérdida por producto")
else:
    print("Advertencia: Estás vendiendo por debajo del costo")