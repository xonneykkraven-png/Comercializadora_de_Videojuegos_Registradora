# ==============================================================================
# BACKEND - Comercializadora de Videojuegos

# ------------------------------------------------------------------------------
# 1. CATÁLOGOS DE DATOS
# ------------------------------------------------------------------------------
import datetime
import sys


consolas = {
    1: ("Nintendo Switch 2", 13999.00),
    2: ("Play Station 5", 14999.00),
    3: ("XBOX Series X", 10999.00),
    4: ("Nintendo Switch 1", 8999.00),
    5: ("XBOX Series S", 12999.00),
    6: ("Accesorios y periféricos", 1999.00)
}

productos = {
    "Súper Mario Bros": 1290.00,
    "Call of Duty": 1499.00,
    "The Legend of Zelda": 1999.00,
    "Minecraft": 1450.00,
    "GTA VI": 1980.00
}

vendedores = [
    {"nombre": "Josué", "experiencia": ""},
    {"nombre": "John", "experiencia": ""},
    {"nombre": "Alfredo", "experiencia": ""}
]


# ------------------------------------------------------------------------------
# 2. REGLAS
# ------------------------------------------------------------------------------
def gestionarSeleccion(opcion, consolasElegidas):
    """Garantiza las reglas de unificación y sustitución de combos."""
    seleccion = list(consolasElegidas)

    if opcion not in seleccion:
        seleccion.append(opcion)
    else:
        seleccion.remove(opcion)

    return seleccion


def calcularTicket(consolasElegidas):
    """Calcula el subtotal y desglose de consolas."""
    ticket = [] 
    precioFinal = 0.0

    for cId in consolasElegidas:
        nombre, precio = consolas[cId]
        ticket.append((nombre, precio))
        precioFinal += precio
    return ticket, precioFinal


def solicitarTexto(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Por favor, ingrese un nombre válido (no puede estar vacío).")


# ------------------------------------------------------------------------------
# GESTIÓN DE PRODUCTOS (agregar / editar / eliminar del catálogo)
# ------------------------------------------------------------------------------

def agregarProductoNuevo(productos, lista_productos):
    """Da de alta un producto nuevo en el catálogo."""
    print("\n--- Agregar producto nuevo ---")

    nombre = solicitarTexto("Nombre del producto nuevo: ")

    # Verificar que no exista un producto con el mismo nombre
    if any(n.lower() == nombre.lower() for n in productos):
        print("Ese producto ya existe en el catálogo.")
        return
    
    # Solicitar precio
    while True:
        try:
            precio = float(input("Precio del producto: $"))

            if precio <= 0:
                raise ValueError

            break

        except ValueError:
            print("Ingresa un precio válido mayor a 0.")

    # Registrar el producto
    productos[nombre] = precio
    lista_productos.append(nombre)

    print(f"-> '{nombre}' se agregó al catálogo con éxito.")

def agregarConsolaNueva(consolas):
    """Da de alta una consola nueva en el catálogo."""
    print("\n--- Agregar consola nueva ---")

    nombre = solicitarTexto("Nombre de la consola nueva: ")

    # Verificar que no exista una consola con el mismo nombre
    if any(n.lower() == nombre.lower() for n, precio in consolas.values()):
        print("Esa consola ya existe en el catálogo.")
        return

    # Solicitar precio
    while True:
        try:
            precio = float(input("Precio de la consola: $"))

            if precio <= 0:
                raise ValueError

            break

        except ValueError:
            print("Ingresa un precio válido mayor a 0.")

    # Generar un nuevo identificador
    nuevo_id = max(consolas.keys(), default=0) + 1

    # Registrar la consola
    consolas[nuevo_id] = (nombre, precio)

    print(f"-> '{nombre}' se agregó al catálogo con éxito.")

def editarConsola(consolas):
    """Permite renombrar, cambiar el precio o eliminar una consola."""
    print("\n--- Editar / eliminar consola ---")
    if not consolas:
        print("No hay consolas en el catálogo.")
        return

    for cId, (nombre, precio) in consolas.items():
        print(f"{cId}. {nombre:<20} ${precio:.2f}")

    try:
        opcion = int(input("Elige la consola a editar (0 para cancelar): "))
    except ValueError:
        print("Por favor, ingresa un número válido.")
        return
    if opcion == 0:
        print("Operación cancelada.")
        return
    if opcion not in consolas:
        print("Opción no válida.")
        return

    nombre_actual, precio_actual = consolas[opcion]
    print(f"\nEditando: {nombre_actual}")
    print("1. Cambiar nombre")
    print("2. Cambiar precio")
    print("3. Eliminar consola")
    print("0. Cancelar")

    try:
        accion = int(input("Elige una opción: "))
    except ValueError:
        print("Por favor, ingresa un número válido.")
        return

    if accion == 1:
        nuevo_nombre = solicitarTexto("Nuevo nombre: ")
        if any(n.lower() == nuevo_nombre.lower() and n != nombre_actual for n, _ in consolas.values()):
            print("Ya existe otra consola con ese nombre.")
            return
        consolas[opcion] = (nuevo_nombre, precio_actual)
        print(f"-> Consola renombrada a '{nuevo_nombre}'.")

    elif accion == 2:
        try:
            nuevo_precio = float(input("Nuevo precio: $"))
            if nuevo_precio <= 0:
                raise ValueError
        except ValueError:
            print("Precio inválido. No se realizaron cambios.")
            return
        consolas[opcion] = (nombre_actual, nuevo_precio)
        print(f"-> Precio de '{nombre_actual}' actualizado a ${nuevo_precio:.2f}.")

    elif accion == 3:
        confirmar = input(f"¿Seguro que deseas eliminar '{nombre_actual}'? (si/no): ").strip().lower()
        if confirmar == "si":
            del consolas[opcion]
            print(f"-> '{nombre_actual}' se eliminó del catálogo.")

    elif accion == 0:
        print("Operación cancelada.")
    else:
        print("Opción no válida.")

def editarProducto(productos, lista_productos, productosElegidos):
    """Permite renombrar, cambiar el precio o eliminar una videojuego."""
    print("\n--- Editar / eliminar videojuego ---")
    if not lista_productos:
        print("No hay productos en el catálogo.")
        return

    for index, nombre in enumerate(lista_productos, start=1):
        print(f"{index}. {nombre:<20} ${productos[nombre]:.2f}")

    try:
        opcion = int(input("Elige el producto a editar (0 para cancelar): "))
    except ValueError:
        print("Por favor, ingresa un número válido.")
        return
    if opcion == 0:
        print("Operación cancelada.")
        return
    if not (1 <= opcion <= len(lista_productos)):
        print("Opción no válida.")
        return

    nombre_actual = lista_productos[opcion - 1]
    print(f"\nEditando: {nombre_actual}")
    print("1. Cambiar nombre")
    print("2. Cambiar precio")
    print("3. Eliminar producto")
    print("0. Cancelar")

    try:
        accion = int(input("Elige una opción: "))
    except ValueError:
        print("Por favor, ingresa un número válido.")
        return

    if accion == 1:
        nuevo_nombre = solicitarTexto("Nuevo nombre: ")
        if any(n.lower() == nuevo_nombre.lower() and n != nombre_actual for n in productos):
            print("Ya existe otro producto con ese nombre.")
            return
        precio = productos.pop(nombre_actual)
        productos[nuevo_nombre] = precio
        lista_productos[lista_productos.index(nombre_actual)] = nuevo_nombre
        if nombre_actual in productosElegidos:
            productosElegidos[nuevo_nombre] = productosElegidos.pop(nombre_actual)
        print(f"-> Producto renombrado a '{nuevo_nombre}'.")

    elif accion == 2:
        try:
            nuevo_precio = float(input("Nuevo precio: $"))
            if nuevo_precio <= 0:
                raise ValueError
        except ValueError:
            print("Precio inválido. No se realizaron cambios.")
            return
        productos[nombre_actual] = nuevo_precio
        print(f"-> Precio de '{nombre_actual}' actualizado a ${nuevo_precio:.2f}.")

    elif accion == 3:
        confirmar = input(f"¿Seguro que deseas eliminar '{nombre_actual}'? (si/no): ").strip().lower()
        if confirmar == "si":
            del productos[nombre_actual]
            lista_productos.remove(nombre_actual)
            productosElegidos.pop(nombre_actual, None)
            print(f"-> '{nombre_actual}' se eliminó del catálogo.")
        else:
            print("Operación cancelada.")

    elif accion == 0:
        print("Operación cancelada.")
    else:
        print("Opción no válida.")


# ------------------------------------------------------------------------------
# GESTIÓN DE VENDEDORES (elegir / agregar / editar / eliminar)
# ------------------------------------------------------------------------------
def agregarVendedor(vendedores):
    """Da de alta un vendedor nuevo en el equipo."""
    print("\n--- Agregar vendedor nuevo ---")
    nombre = solicitarTexto("Nombre completo: ")
    if any(v["nombre"].lower() == nombre.lower() for v in vendedores):
        print("Ya existe un vendedor con ese nombre.")
        return
    experiencia = input("Experiencia (ej. 3 años, opcional): ").strip()
    vendedores.append({"nombre": nombre, "experiencia": experiencia})
    print(f"-> '{nombre}' se agregó al equipo con éxito.")


def editarVendedor(vendedores):
    """Permite renombrar, cambiar la experiencia o eliminar a un vendedor."""
    print("\n--- Editar / eliminar vendedor ---")
    if not vendedores:
        print("No hay vendedores registrados.")
        return

    for index, v in enumerate(vendedores, start=1):
        exp = f" ({v['experiencia']})" if v["experiencia"] else ""
        print(f"{index}. {v['nombre']}{exp}")

    try:
        opcion = int(input("Elige el vendedor a editar (0 para cancelar): "))
    except ValueError:
        print("Por favor, ingresa un número válido.")
        return
    if opcion == 0:
        print("Operación cancelada.")
        return
    if not (1 <= opcion <= len(vendedores)):
        print("Opción no válida.")
        return

    vendedor = vendedores[opcion - 1]
    print(f"\nEditando: {vendedor['nombre']}")
    print("1. Cambiar nombre")
    print("2. Cambiar experiencia")
    print("3. Eliminar vendedor")
    print("0. Cancelar")

    try:
        accion = int(input("Elige una opción: "))
    except ValueError:
        print("Por favor, ingresa un número válido.")
        return

    if accion == 1:
        nuevo_nombre = solicitarTexto("Nuevo nombre: ")
        if any(v["nombre"].lower() == nuevo_nombre.lower() and v is not vendedor for v in vendedores):
            print("Ya existe otro vendedor con ese nombre.")
            return
        vendedor["nombre"] = nuevo_nombre
        print(f"-> Vendedor renombrado a '{nuevo_nombre}'.")

    elif accion == 2:
        vendedor["experiencia"] = input("Nueva experiencia: ").strip()
        print(f"-> Experiencia de '{vendedor['nombre']}' actualizada.")

    elif accion == 3:
        confirmar = input(f"¿Seguro que deseas eliminar a '{vendedor['nombre']}'? (si/no): ").strip().lower()
        if confirmar == "si":
            vendedores.remove(vendedor)
            print(f"-> '{vendedor['nombre']}' se eliminó del equipo.")
        else:
            print("Operación cancelada.")

    elif accion == 0:
        print("Operación cancelada.")
    else:
        print("Opción no válida.")


def elegirVendedor(vendedores):
    """Deja escribir el nombre del vendedor libremente o elegir uno ya registrado."""
    while True:
        print("\n--- VENDEDORES DISPONIBLES ---")
        for index, v in enumerate(vendedores, start=1):
            exp = f" ({v['experiencia']})" if v["experiencia"] else ""
            print(f"{index}. {v['nombre']}{exp}")
        print("\nEscribe el número de un vendedor, o escribe directamente su nombre.")
        print("También puedes escribir 'nuevo' para agregar un vendedor o 'editar' para editar/eliminar uno.")
        entrada = input("Vendedor: ").strip()

        if not entrada:
            print("Por favor, ingresa un nombre o número válido.")
            continue

        if entrada.lower() == "nuevo":
            agregarVendedor(vendedores)
            continue

        if entrada.lower() == "editar":
            editarVendedor(vendedores)
            continue

        if entrada.isdigit():
            idx = int(entrada)
            if 1 <= idx <= len(vendedores):
                return vendedores[idx - 1]["nombre"]
            print("Número fuera de rango.")
            continue

        # Nombre escrito libremente: si coincide con uno existente lo usa tal cual,
        # si no, se toma como un vendedor nuevo (no registrado en el catálogo).
        coincidencia = next((v for v in vendedores if v["nombre"].lower() == entrada.lower()), None)

        if coincidencia:
            return coincidencia["nombre"]
        else:
            print(f"No se encontró un vendedor con el nombre '{entrada}'.Escoja uno válido.")


def calcularTotalProductos(productosElegidos):
    """Calcula el subtotal correspondiente a los productos seleccionados."""
    subtotal = 0.0
    for nombre, cantidad in productosElegidos.items():
        precio_unitario = productos[nombre]
        subtotal += precio_unitario * cantidad
    return subtotal

def tipo_de_pago(totalaPagar):

    print("\n---Pago---")
    print("\n---Seleccione el tipo de pago:---")
    print("1. Efectivo")
    print("2. Tarjeta de crédito/débito")

    while True:
        try:
            opcion_pago = int(input("Ingrese el número correspondiente al tipo de pago: "))
            if opcion_pago == 1:
                print(f"Pago en efectivo. Total a pagar: ${totalaPagar:.2f}")
                print("Ingrese el monto a pagar:")
                while True:
                    try:
                        monto_pagado = float(input())
                        if monto_pagado < totalaPagar or monto_pagado <= 0:
                            print(f"El monto insuficiente. Ingrese un monto igual o mayor a ${totalaPagar:.2f}.")
                        else:
                            cambio = monto_pagado - totalaPagar
                            print(f"Pago recibido: ${monto_pagado:.2f}")
                            print(f"Cambio a devolver: ${cambio:.2f}")
                            return opcion_pago,monto_pagado,cambio, totalaPagar
                    except ValueError:
                        print("Por favor, ingrese un número válido.")
            elif opcion_pago == 2:
                print(f"Pago con tarjeta. Total a pagar: ${totalaPagar:.2f}")
                monto_pagado = totalaPagar
                cambio = 0.00
                return opcion_pago, monto_pagado, cambio, totalaPagar
            else:
                print("Opción no válida. Intente nuevamente.")

        except ValueError:
            print("Por favor, ingrese un número válido.")



#INICIAR SESIÓN
print("====================================================")
print("         INICIO DE SESIÓN DE USUARIOS       ")
print("====================================================","\n")
usuarios=[]
usuarioAutorizado = input("Ingresa el usuario autorizado: ").strip()
password = input("Ingresa la contraseña: ").strip()
usuarios.append((usuarioAutorizado, password))


# ------------------------------------------------------------------------------
# 3. PROCESAMIENTO y AUTENTIFICACIÓN
# ------------------------------------------------------------------------------

print("====================================================")
print("         AUTENTIFICACIÓN DE USUARIOS       ")
print("====================================================","\n")
while True:
    usuarioAutorizado = input("Ingresa el usuario: ").strip()
    password = input("Ingresa su contraseña: ").strip()

    if (usuarioAutorizado, password) in usuarios:
        print("\n¡Acceso autorizado!, ¡Bienvenido al sistema!\n")
        break
    else:
        print("\nUsuario o contraseña incorrectos. Intente nuevamente.\n")


#BIENVENIDA
print("============================================================================")
print("         BIENVENIDO AL CAJERO DE COMERCIALIZADORA DE VIDEOJUEGOS       ")
print("============================================================================","\n")
cliente = solicitarTexto("Ingresa el nombre del cliente: ")
vendedor = elegirVendedor(vendedores)

# --- SELECCIÓN DE CONSOLAS ---
consolasElegidas = []

while True:
        print("\n--- MENÚ DE CONSOLAS ---")
        for sId, (nombre, precio) in consolas.items():
            print(f"{sId}. {nombre} - ${precio:.2f}")

        try:
            opcion = int(input("Elige una consola: "))

            if opcion == -1:
                agregarConsolaNueva(consolas)
                continue
            if opcion == -2:
                editarConsola(consolas)
                continue

            if opcion in consolas:
                consolasElegidas = gestionarSeleccion(opcion, consolasElegidas)
                print(f"Consolas actuales en tu lista: {consolasElegidas}")
            else:
                print("Opción no válida. Intenta de nuevo.")
                continue
        except ValueError:
            print("Por favor, ingresa un número entero válido.")
            continue


        while True:
            respuesta = input("¿Deseas agregar otra consola? (si/no): ").strip().lower()
            if respuesta == "si":
                break
            elif respuesta == "no":
                break
            else:
                print("Opción no válida. Por favor ingresa si o no.")

        if respuesta == "no":
            break

# --- SELECCIÓN DE PRODUCTOS ---
productosElegidos = {}
lista_productos = list(productos.keys())

while True:
    print("\n=============================================")
    print("            CATÁLOGO DE PRODUCTOS            ")
    print("=============================================")
    
    for index, nombre in enumerate(lista_productos, start=1):
        precio = productos[nombre]
        print(f"{index}. {nombre:<20} ${precio:.2f}")
    print("-1. Eliminar / Restar un producto")
    print("-2. Agregar producto nuevo al catálogo")
    print("-3. Editar / eliminar un producto del catálogo")
    print("0. Finalizar selección de productos")

    try:
        opcion_p = int(input("\nElige un producto (-1 quitar, -2 agregar, -3 editar, 0 terminar): "))

        if opcion_p == 0:
            break

        elif opcion_p == -2:
            agregarProductoNuevo(productos, lista_productos)

        elif opcion_p == -3:
            editarProducto(productos, lista_productos, productosElegidos)

        elif opcion_p == -1:
            if productosElegidos:
                print("\n--- PRODUCTOS EN TU LISTA ---")
                for p_nombre, p_cantidad in productosElegidos.items():
                    print(f" • {p_nombre}: {p_cantidad} unidad(es)")

                prod_quitar = input("Ingresa el nombre del producto a restar: ").strip().lower()

                clave_encontrada = None
                for p_nombre in productosElegidos:
                    if p_nombre.lower() == prod_quitar:
                        clave_encontrada = p_nombre
                        break

                if clave_encontrada:
                    productosElegidos[clave_encontrada] -= 1
                    if productosElegidos[clave_encontrada] == 0:
                        del productosElegidos[clave_encontrada]
                    print(f"-> Se ha descontado una unidad de '{clave_encontrada}'.")
                else:
                    print("Producto no encontrado en tu lista.")
            else:
                print("No hay productos en tu lista para eliminar.")

        elif 1 <= opcion_p <= len(lista_productos):
            prod_nombre = lista_productos[opcion_p - 1]
            productosElegidos[prod_nombre] = productosElegidos.get(prod_nombre, 0) + 1
            print(f"-> ¡Agregado! Total {prod_nombre}: {productosElegidos[prod_nombre]}")

        else:
            print("Opción no válida. Intenta de nuevo.")

    except ValueError:
        print("Por favor, ingresa un número válido.")

# ------------------------------------------------------------------------------
# 4. PROCESAR Y MOSTRAR TICKET FINAL
# ------------------------------------------------------------------------------
ticket, totalConsolas = calcularTicket(consolasElegidas)
totalProductos = calcularTotalProductos(productosElegidos)
totalGeneral = totalConsolas + totalProductos
print("\n=============================================")
print("             RESUMEN PREVIO DE COMPRA                ")
print("=============================================")
print(f"Subtotal Consolas:                 ${totalConsolas:.2f}")
print(f"Subtotal Productos:                 ${totalProductos:.2f}")
print(f"Subtotal Acumulado:                 ${totalGeneral:.2f}")

#Confirmación de compra
while True:
    confirmar = input("¿Desea confirmar la compra? (si/no): ").strip().lower()
    if confirmar in ("si", "no"):
        break
    print("Opción no válida. Por favor ingresa si o no.")

if confirmar == "no":
    print("\nVenta cancelada. Saliendo del sistema...") 
    sys.exit()

# La lógica de negocio va FUERA del bucle de validación
totalPagar=totalGeneral

if totalPagar == 0:
    print("\nNo se seleccionó ninguna consola o producto. Venta finalizada.")
    sys.exit()

pago, monto_pagado, cambio, totalPagar = tipo_de_pago(totalPagar)


# ------------------------------------------------------------------------------

# Marca de tiempo única
fechaActual = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

# Nombre de archivo
nombreArchivo = f"ticket_{cliente.replace(' ', '_')}_{fechaActual}.txt"

with open(nombreArchivo, "w", encoding="utf-8") as f:
    f.write("=============================================\n")
    f.write("             TICKET DE COMPRA                \n")
    f.write("=============================================\n")
    f.write(f"Cliente:   {cliente}\n")
    f.write(f"Atendió:   {vendedor}\n")
    f.write("---------------------------------------------\n")

    f.write("CONSOLAS:\n")
    if ticket:
        for concepto, precio in ticket:
            f.write(f" • {concepto:<30} ${precio:.2f}\n")
    else:
        f.write(" • Sin consolas\n")

    f.write("\nPRODUCTOS:\n")
    if productosElegidos:
        for nombre, cantidad in productosElegidos.items():
            subtotal_item = productos[nombre] * cantidad
            f.write(f" • {cantidad}x {nombre:<27} ${subtotal_item:.2f}\n")
    else:
        f.write(" • Sin productos\n")

    f.write("---------------------------------------------\n")
    f.write(f"Subtotal Consolas:                 ${totalConsolas:.2f}\n")
    f.write(f"Subtotal Productos:                 ${totalProductos:.2f}\n")
    f.write(f"TOTAL A PAGAR:                      ${totalPagar:.2f}\n")
    f.write(f"Tipo de pago:                       {'Efectivo' if pago == 1 else 'Tarjeta'}\n")
    f.write(f"Monto pagado:                       ${monto_pagado:.2f}\n")
    f.write(f"Cambio a devolver:                  ${cambio:.2f}\n")
    f.write("=============================================\n")

print(f"\n¡Ticket guardado exitosamente como '{nombreArchivo}'!")
