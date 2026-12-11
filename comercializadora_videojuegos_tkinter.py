
# ==============================================================================
# COMERCIALIZADORA DE VIDEOJUEGOS
# Interfaz gráfica con Tkinter
# ==============================================================================

import datetime
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, filedialog
from pathlib import Path

# ------------------------------------------------------------------------------
# 1. CATÁLOGOS
# ------------------------------------------------------------------------------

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
# 2. REGLAS DE NEGOCIO
# ------------------------------------------------------------------------------

def gestionarSeleccion(opcion, consolasElegidas):
    seleccion = list(consolasElegidas)

    if opcion not in seleccion:
        seleccion.append(opcion)
    else:
        seleccion.remove(opcion)

    return seleccion


def calcularTicket(consolasElegidas):
    ticket = []
    precioFinal = 0.0

    for cId in consolasElegidas:
        nombre, precio = consolas[cId]
        ticket.append((nombre, precio))
        precioFinal += precio

    return ticket, precioFinal


def calcularTotalProductos(productosElegidos):
    subtotal = 0.0

    for nombre, cantidad in productosElegidos.items():
        subtotal += productos[nombre] * cantidad

    return subtotal


# ------------------------------------------------------------------------------
# 3. INTERFAZ GRÁFICA
# ------------------------------------------------------------------------------

class ComercializadoraApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Comercializadora de Videojuegos | Punto de venta")
        self.root.geometry("1180x760")
        self.root.minsize(1000, 680)
        self.root.configure(bg="#10141f")

        self.bg = "#10141f"
        self.panel = "#191f2d"
        self.panel2 = "#202839"
        self.text = "#f2f5fa"
        self.muted = "#9ba8ba"
        self.accent = "#6c8cff"
        self.green = "#35c48b"
        self.red = "#ed6675"
        self.line = "#303b50"

        self.usuarios = []
        self.cliente_var = tk.StringVar()
        self.vendedor_var = tk.StringVar()
        self.busqueda_var = tk.StringVar()
        self.productos_busqueda_var = tk.StringVar()

        self.consolasElegidas = []
        self.productosElegidos = {}
        self.lista_productos = list(productos.keys())
        self.producto_seleccionado = None

        self._configurar_estilos()
        self.mostrar_registro()

    # ---------------------------- ESTILOS -------------------------------------

    def _configurar_estilos(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=self.panel2,
            foreground=self.text,
            fieldbackground=self.panel2,
            rowheight=30,
            borderwidth=0,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#29354a",
            foreground=self.text,
            font=("Segoe UI", 10, "bold"),
            relief="flat"
        )

        style.map("Treeview", background=[("selected", self.accent)])

        style.configure(
            "TCombobox",
            fieldbackground=self.panel2,
            background=self.panel2,
            foreground=self.text,
            arrowcolor=self.text
        )

    def limpiar(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def crear_boton(self, parent, texto, comando, color=None, ancho=None):
        color = color or self.accent

        return tk.Button(
            parent,
            text=texto,
            command=comando,
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            relief="flat",
            bd=0,
            font=("Segoe UI", 10, "bold"),
            padx=14,
            pady=9,
            cursor="hand2",
            width=ancho
        )

    def etiqueta(self, parent, texto, size=10, color=None, bold=False):
        return tk.Label(
            parent,
            text=texto,
            bg=parent.cget("bg"),
            fg=color or self.text,
            font=("Segoe UI", size, "bold" if bold else "normal")
        )

    def crear_panel(self, parent, padx=16, pady=14):
        frame = tk.Frame(
            parent,
            bg=self.panel,
            highlightbackground=self.line,
            highlightthickness=1
        )
        frame.pack_propagate(False)
        return frame

    # -------------------------- REGISTRO ---------------------------------------

    def mostrar_registro(self):
        self.limpiar()

        cont = tk.Frame(self.root, bg=self.bg)
        cont.place(relx=0.5, rely=0.5, anchor="center",
                   width=500, height=520)

        tk.Label(
            cont, text="🎮", bg=self.bg, fg=self.text,
            font=("Segoe UI Emoji", 38)
        ).pack(pady=(10, 4))

        tk.Label(
            cont, text="COMERCIALIZADORA", bg=self.bg, fg=self.text,
            font=("Segoe UI", 21, "bold")
        ).pack()

        tk.Label(
            cont, text="Configuración de acceso", bg=self.bg,
            fg=self.muted, font=("Segoe UI", 11)
        ).pack(pady=(4, 22))

        card = tk.Frame(
            cont, bg=self.panel, padx=28, pady=18,
            highlightbackground=self.line, highlightthickness=1
        )
        card.pack(fill="both", expand=True)

        tk.Label(
            card, text="Crea las credenciales autorizadas",
            bg=self.panel, fg=self.text,
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w", pady=(0, 15))

        tk.Label(card, text="Usuario", bg=self.panel, fg=self.muted).pack(anchor="w")

        self.reg_usuario = tk.Entry(
            card, font=("Segoe UI", 11), bg=self.panel2,
            fg=self.text, insertbackground=self.text, relief="flat"
        )
        self.reg_usuario.pack(fill="x", ipady=9, pady=(5, 14))

        tk.Label(card, text="Contraseña", bg=self.panel, fg=self.muted).pack(anchor="w")

        self.reg_password = tk.Entry(
            card, show="•", font=("Segoe UI", 11), bg=self.panel2,
            fg=self.text, insertbackground=self.text, relief="flat"
        )
        self.reg_password.pack(fill="x", ipady=9, pady=(5, 5))

        self.reg_usuario.bind(
            "<Return>", lambda e: self.reg_password.focus_set()
        )
        self.reg_password.bind(
            "<Return>", lambda e: self.registrar_usuario()
        )

        tk.Label(
            card, text="Presiona ENTER para continuar",
            bg=self.panel, fg=self.accent,
            font=("Segoe UI", 9, "bold")
        ).pack(pady=(8, 12))

        self.crear_boton(
            card, "CONTINUAR AL INICIO DE SESIÓN",
            self.registrar_usuario
        ).pack(fill="x")

        tk.Label(
            card,
            text="Las credenciales se mantienen durante esta ejecución.",
            bg=self.panel, fg=self.muted,
            font=("Segoe UI", 8)
        ).pack(pady=(12, 0))

    def registrar_usuario(self):
        usuario = self.reg_usuario.get().strip()
        password = self.reg_password.get().strip()

        if not usuario or not password:
            messagebox.showwarning(
                "Datos incompletos",
                "Debes escribir un usuario y una contraseña para continuar.",
                parent=self.root
            )
            return

        self.usuarios.clear()
        self.usuarios.append((usuario, password))
        self.root.after_idle(self.mostrar_login)

    # -------------------------- INICIO DE SESIÓN -------------------------------

    def mostrar_login(self):
        self.limpiar()

        cont = tk.Frame(self.root, bg=self.bg)
        cont.place(relx=0.5, rely=0.5, anchor="center",
                   width=430, height=400)

        tk.Label(
            cont, text="🎮", bg=self.bg, fg=self.text,
            font=("Segoe UI Emoji", 38)
        ).pack(pady=(10, 4))

        tk.Label(
            cont, text="BIENVENIDO", bg=self.bg, fg=self.text,
            font=("Segoe UI", 22, "bold")
        ).pack()

        tk.Label(
            cont,
            text="Inicia sesión para acceder al punto de venta",
            bg=self.bg, fg=self.muted
        ).pack(pady=(4, 20))

        card = tk.Frame(
            cont, bg=self.panel, padx=28, pady=25,
            highlightbackground=self.line, highlightthickness=1
        )
        card.pack(fill="both", expand=True)

        tk.Label(card, text="Usuario", bg=self.panel, fg=self.muted).pack(anchor="w")

        self.login_usuario = tk.Entry(
            card, font=("Segoe UI", 11), bg=self.panel2,
            fg=self.text, insertbackground=self.text, relief="flat"
        )
        self.login_usuario.pack(fill="x", ipady=9, pady=(5, 14))

        tk.Label(card, text="Contraseña", bg=self.panel, fg=self.muted).pack(anchor="w")

        self.login_password = tk.Entry(
            card, show="•", font=("Segoe UI", 11), bg=self.panel2,
            fg=self.text, insertbackground=self.text, relief="flat"
        )
        self.login_password.pack(fill="x", ipady=9, pady=(5, 18))

        if self.usuarios:
            self.login_usuario.insert(0, self.usuarios[0][0])

        self.login_usuario.bind(
            "<Return>", lambda e: self.login_password.focus_set()
        )
        self.login_password.bind(
            "<Return>", lambda e: self.autenticar()
        )

        self.crear_boton(
            card, "INICIAR SESIÓN", self.autenticar
        ).pack(fill="x")

        self.root.update_idletasks()
        self.login_password.focus_set()

    def autenticar(self):
        credenciales = (
            self.login_usuario.get().strip(),
            self.login_password.get().strip()
        )

        if credenciales in self.usuarios:
            self.mostrar_punto_venta()
        else:
            messagebox.showerror(
                "Acceso denegado",
                "Usuario o contraseña incorrectos."
            )

    # ------------------------------ PUNTO DE VENTA -----------------------------

    def mostrar_punto_venta(self):
        self.limpiar()

        header = tk.Frame(self.root, bg="#171e2c", height=76)
        header.pack(fill="x")
        header.pack_propagate(False)

        left = tk.Frame(header, bg="#171e2c")
        left.pack(side="left", padx=24, pady=13)

        tk.Label(
            left, text="🎮  GAME STORE", bg="#171e2c",
            fg=self.text, font=("Segoe UI", 18, "bold")
        ).pack(anchor="w")

        tk.Label(
            left,
            text="PUNTO DE VENTA  •  COMERCIALIZADORA DE VIDEOJUEGOS",
            bg="#171e2c", fg=self.muted, font=("Segoe UI", 8)
        ).pack(anchor="w")

        self.crear_boton(
            header, "Administrar vendedores",
            self.ventana_vendedores, self.panel2
        ).pack(side="right", padx=22, pady=18)

        contenido = tk.Frame(self.root, bg=self.bg, padx=18, pady=12)
        contenido.pack(fill="both", expand=True)

        datos = tk.Frame(
            contenido, bg=self.panel, padx=14, pady=10,
            highlightbackground=self.line, highlightthickness=1
        )
        datos.pack(side="top", fill="x", pady=(0, 10))

        tk.Label(
            datos, text="CLIENTE", bg=self.panel, fg=self.muted,
            font=("Segoe UI", 8, "bold")
        ).grid(row=0, column=0, sticky="w")

        tk.Entry(
            datos, textvariable=self.cliente_var,
            bg=self.panel2, fg=self.text,
            insertbackground=self.text, relief="flat",
            font=("Segoe UI", 10), width=35
        ).grid(row=1, column=0, sticky="ew", padx=(0, 18), ipady=7)

        tk.Label(
            datos, text="VENDEDOR", bg=self.panel, fg=self.muted,
            font=("Segoe UI", 8, "bold")
        ).grid(row=0, column=1, sticky="w")

        self.vendedor_combo = ttk.Combobox(
            datos, textvariable=self.vendedor_var,
            state="readonly",
            values=[v["nombre"] for v in vendedores],
            width=28
        )
        self.vendedor_combo.grid(row=1, column=1, sticky="ew", ipady=5)

        if vendedores:
            self.vendedor_combo.current(0)

        datos.columnconfigure(0, weight=2)
        datos.columnconfigure(1, weight=1)

        # ----------------------------------------------------------------------
        # IMPORTANTE: EL FOOTER SE EMPACA ANTES QUE LAS TABLAS.
        # ASÍ SE RESERVA SU ESPACIO Y NO QUEDA FUERA DE LA VENTANA.
        # ----------------------------------------------------------------------

        footer = tk.Frame(
            contenido, bg="#171e2c", padx=18, pady=12
        )
        footer.pack(side="bottom", fill="x", pady=(10, 0))

        self.resumen_var = tk.StringVar()

        tk.Label(
            footer, textvariable=self.resumen_var,
            bg="#171e2c", fg=self.text,
            font=("Segoe UI", 11, "bold")
        ).pack(side="left")

        self.crear_boton(
            footer, "Finalizar compra y cobrar",
            self.confirmar_compra, self.green
        ).pack(side="right")

        self.crear_boton(
            footer, "Limpiar venta",
            self.limpiar_venta, self.panel2
        ).pack(side="right", padx=8)

        # TABLAS

        columnas = tk.Frame(contenido, bg=self.bg)
        columnas.pack(side="top", fill="both", expand=True)

        columnas.columnconfigure(0, weight=1, uniform="col")
        columnas.columnconfigure(1, weight=1, uniform="col")
        columnas.rowconfigure(0, weight=1)

        # CONSOLAS

        cons_frame = tk.Frame(
            columnas, bg=self.panel, padx=14, pady=12,
            highlightbackground=self.line, highlightthickness=1
        )
        cons_frame.grid(
            row=0, column=0, sticky="nsew", padx=(0, 8)
        )

        tk.Label(
            cons_frame, text="CONSOLAS Y ACCESORIOS",
            bg=self.panel, fg=self.text,
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w")

        tk.Label(
            cons_frame,
            text="Selecciona una consola para agregarla o quitarla.",
            bg=self.panel, fg=self.muted,
            font=("Segoe UI", 9)
        ).pack(anchor="w", pady=(3, 10))

        self.consolas_tree = ttk.Treeview(
            cons_frame, columns=("precio", "estado"),
            show="headings", height=6, selectmode="browse"
        )

        self.consolas_tree.heading("precio", text="PRECIO")
        self.consolas_tree.heading("estado", text="SELECCIÓN")
        self.consolas_tree.column("precio", width=105, anchor="e")
        self.consolas_tree.column("estado", width=100, anchor="center")
        self.consolas_tree.pack(fill="both", expand=True)

        self.consolas_tree.bind(
            "<Double-1>", lambda e: self.alternar_consola()
        )

        botones_c = tk.Frame(cons_frame, bg=self.panel)
        botones_c.pack(fill="x", pady=(10, 0))

        self.crear_boton(
            botones_c, "Agregar / quitar", self.alternar_consola
        ).pack(side="left")

        self.crear_boton(
            botones_c, "＋ Nueva", self.agregar_consola, self.panel2
        ).pack(side="left", padx=6)

        self.crear_boton(
            botones_c, "Editar / eliminar",
            self.editar_consola, self.panel2
        ).pack(side="left")

        # PRODUCTOS

        prod_frame = tk.Frame(
            columnas, bg=self.panel, padx=14, pady=12,
            highlightbackground=self.line, highlightthickness=1
        )
        prod_frame.grid(
            row=0, column=1, sticky="nsew", padx=(8, 0)
        )

        tk.Label(
            prod_frame, text="VIDEOJUEGOS Y PRODUCTOS",
            bg=self.panel, fg=self.text,
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w")

        tk.Label(
            prod_frame,
            text="Agrega unidades; puedes restarlas desde el carrito.",
            bg=self.panel, fg=self.muted,
            font=("Segoe UI", 9)
        ).pack(anchor="w", pady=(3, 10))

        self.productos_tree = ttk.Treeview(
            prod_frame, columns=("precio", "cantidad"),
            show="headings", height=6
        )

        self.productos_tree.heading("precio", text="PRECIO UNITARIO")
        self.productos_tree.heading("cantidad", text="EN CARRITO")
        self.productos_tree.column("precio", width=125, anchor="e")
        self.productos_tree.column("cantidad", width=100, anchor="center")
        self.productos_tree.pack(fill="both", expand=True)

        self.productos_tree.bind(
            "<Double-1>", lambda e: self.agregar_producto()
        )

        botones_p = tk.Frame(prod_frame, bg=self.panel)
        botones_p.pack(fill="x", pady=(10, 0))

        self.crear_boton(
            botones_p, "＋ Agregar unidad", self.agregar_producto
        ).pack(side="left")

        self.crear_boton(
            botones_p, "− Restar unidad",
            self.restar_producto, self.panel2
        ).pack(side="left", padx=6)

        self.crear_boton(
            botones_p, "Nuevo producto",
            self.agregar_producto_catalogo, self.panel2
        ).pack(side="left")

        self.crear_boton(
            botones_p, "Editar catálogo",
            self.editar_producto, self.panel2
        ).pack(side="left", padx=6)

        self.actualizar_tablas()

    def actualizar_tablas(self):
        if not hasattr(self, "consolas_tree") or not self.consolas_tree.winfo_exists():
            return

        for item in self.consolas_tree.get_children():
            self.consolas_tree.delete(item)

        for c_id, (nombre, precio) in consolas.items():
            estado = "En carrito" if c_id in self.consolasElegidas else "—"

            self.consolas_tree.insert(
                "", "end", iid=str(c_id),
                values=(f"${precio:,.2f}", estado),
                text=nombre
            )

        self.consolas_tree.configure(show="tree headings")
        self.consolas_tree.heading("#0", text="CONSOLA")
        self.consolas_tree.column("#0", width=210)

        for item in self.productos_tree.get_children():
            self.productos_tree.delete(item)

        for nombre in self.lista_productos:
            if nombre in productos:
                cantidad = self.productosElegidos.get(nombre, 0)

                self.productos_tree.insert(
                    "", "end", iid=nombre,
                    text=nombre,
                    values=(f"${productos[nombre]:,.2f}", cantidad)
                )

        self.productos_tree.configure(show="tree headings")
        self.productos_tree.heading("#0", text="PRODUCTO")
        self.productos_tree.column("#0", width=190)

        _, total_c = calcularTicket(self.consolasElegidas)
        total_p = calcularTotalProductos(self.productosElegidos)

        self.resumen_var.set(
            f"Consolas: ${total_c:,.2f}     "
            f"Productos: ${total_p:,.2f}     "
            f"TOTAL: ${total_c + total_p:,.2f}"
        )

    # -------------------------- GESTIÓN DE CONSOLAS ----------------------------

    def alternar_consola(self):
        seleccionado = self.consolas_tree.selection()

        if not seleccionado:
            messagebox.showinfo(
                "Selecciona una consola",
                "Primero selecciona una consola de la lista."
            )
            return

        c_id = int(seleccionado[0])
        self.consolasElegidas = gestionarSeleccion(
            c_id, self.consolasElegidas
        )
        self.actualizar_tablas()

    def agregar_consola(self):
        nombre = simpledialog.askstring(
            "Nueva consola", "Nombre de la consola:", parent=self.root
        )

        if nombre is None:
            return

        nombre = nombre.strip()

        if not nombre:
            messagebox.showwarning(
                "Dato inválido", "El nombre no puede estar vacío."
            )
            return

        if any(n.lower() == nombre.lower() for n, _ in consolas.values()):
            messagebox.showwarning(
                "Duplicado", "Esa consola ya existe."
            )
            return

        precio = self.pedir_precio("Nueva consola")

        if precio is None:
            return

        nuevo_id = max(consolas.keys(), default=0) + 1
        consolas[nuevo_id] = (nombre, precio)
        self.actualizar_tablas()

    def editar_consola(self):
        seleccionado = self.consolas_tree.selection()

        if not seleccionado:
            messagebox.showinfo(
                "Selecciona una consola",
                "Selecciona la consola que deseas editar."
            )
            return

        c_id = int(seleccionado[0])
        nombre, precio = consolas[c_id]

        ventana = tk.Toplevel(self.root)
        ventana.title("Editar consola")
        ventana.configure(bg=self.panel)
        ventana.resizable(False, False)
        ventana.transient(self.root)
        ventana.grab_set()

        tk.Label(
            ventana, text="Nombre", bg=self.panel, fg=self.text
        ).pack(anchor="w", padx=18, pady=(16, 4))

        nombre_var = tk.StringVar(value=nombre)

        tk.Entry(
            ventana, textvariable=nombre_var,
            bg=self.panel2, fg=self.text,
            insertbackground=self.text, relief="flat", width=35
        ).pack(padx=18, ipady=7)

        tk.Label(
            ventana, text="Precio", bg=self.panel, fg=self.text
        ).pack(anchor="w", padx=18, pady=(12, 4))

        precio_var = tk.StringVar(value=str(precio))

        tk.Entry(
            ventana, textvariable=precio_var,
            bg=self.panel2, fg=self.text,
            insertbackground=self.text, relief="flat", width=35
        ).pack(padx=18, ipady=7)

        def guardar():
            nuevo = nombre_var.get().strip()

            try:
                nuevo_precio = float(precio_var.get())

                if not nuevo or nuevo_precio <= 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Datos inválidos", "Revisa el nombre y el precio."
                )
                return

            if any(
                n.lower() == nuevo.lower() and i != c_id
                for i, (n, _) in consolas.items()
            ):
                messagebox.showerror(
                    "Duplicado", "Ya existe una consola con ese nombre."
                )
                return

            consolas[c_id] = (nuevo, nuevo_precio)
            ventana.destroy()
            self.actualizar_tablas()

        acciones = tk.Frame(ventana, bg=self.panel)
        acciones.pack(fill="x", padx=18, pady=18)

        self.crear_boton(
            acciones, "Guardar cambios", guardar
        ).pack(side="left")

        self.crear_boton(
            acciones, "Eliminar",
            lambda: self.eliminar_consola(c_id, ventana), self.red
        ).pack(side="left", padx=7)

    def eliminar_consola(self, c_id, ventana):
        nombre = consolas[c_id][0]

        if messagebox.askyesno(
            "Confirmar eliminación",
            f"¿Deseas eliminar '{nombre}' del catálogo?"
        ):
            del consolas[c_id]

            if c_id in self.consolasElegidas:
                self.consolasElegidas.remove(c_id)

            ventana.destroy()
            self.actualizar_tablas()

    # -------------------------- GESTIÓN DE PRODUCTOS ---------------------------

    def agregar_producto(self):
        seleccionado = self.productos_tree.selection()

        if not seleccionado:
            messagebox.showinfo(
                "Selecciona un producto",
                "Selecciona un videojuego de la lista."
            )
            return

        nombre = seleccionado[0]
        self.productosElegidos[nombre] = (
            self.productosElegidos.get(nombre, 0) + 1
        )
        self.actualizar_tablas()

    def restar_producto(self):
        seleccionado = self.productos_tree.selection()

        if not seleccionado:
            messagebox.showinfo(
                "Selecciona un producto",
                "Selecciona un producto para restarlo."
            )
            return

        nombre = seleccionado[0]

        if self.productosElegidos.get(nombre, 0) <= 0:
            messagebox.showinfo(
                "Carrito vacío",
                "Ese producto no está en el carrito."
            )
            return

        self.productosElegidos[nombre] -= 1

        if self.productosElegidos[nombre] == 0:
            del self.productosElegidos[nombre]

        self.actualizar_tablas()

    def agregar_producto_catalogo(self):
        nombre = simpledialog.askstring(
            "Nuevo producto", "Nombre del producto:", parent=self.root
        )

        if nombre is None:
            return

        nombre = nombre.strip()

        if not nombre:
            messagebox.showwarning(
                "Dato inválido", "El nombre no puede estar vacío."
            )
            return

        if any(n.lower() == nombre.lower() for n in productos):
            messagebox.showwarning(
                "Duplicado", "Ese producto ya existe."
            )
            return

        precio = self.pedir_precio("Nuevo producto")

        if precio is None:
            return

        productos[nombre] = precio
        self.lista_productos.append(nombre)
        self.actualizar_tablas()

    def editar_producto(self):
        seleccionado = self.productos_tree.selection()

        if not seleccionado:
            messagebox.showinfo(
                "Selecciona un producto",
                "Selecciona el producto que deseas editar."
            )
            return

        nombre = seleccionado[0]

        ventana = tk.Toplevel(self.root)
        ventana.title("Editar producto")
        ventana.configure(bg=self.panel)
        ventana.resizable(False, False)
        ventana.transient(self.root)
        ventana.grab_set()

        tk.Label(
            ventana, text="Nombre", bg=self.panel, fg=self.text
        ).pack(anchor="w", padx=18, pady=(16, 4))

        nombre_var = tk.StringVar(value=nombre)

        tk.Entry(
            ventana, textvariable=nombre_var,
            bg=self.panel2, fg=self.text,
            insertbackground=self.text, relief="flat", width=35
        ).pack(padx=18, ipady=7)

        tk.Label(
            ventana, text="Precio", bg=self.panel, fg=self.text
        ).pack(anchor="w", padx=18, pady=(12, 4))

        precio_var = tk.StringVar(value=str(productos[nombre]))

        tk.Entry(
            ventana, textvariable=precio_var,
            bg=self.panel2, fg=self.text,
            insertbackground=self.text, relief="flat", width=35
        ).pack(padx=18, ipady=7)

        def guardar():
            nuevo = nombre_var.get().strip()

            try:
                nuevo_precio = float(precio_var.get())

                if not nuevo or nuevo_precio <= 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Datos inválidos", "Revisa el nombre y el precio."
                )
                return

            if any(
                n.lower() == nuevo.lower() and n != nombre
                for n in productos
            ):
                messagebox.showerror(
                    "Duplicado", "Ya existe otro producto con ese nombre."
                )
                return

            productos.pop(nombre)
            productos[nuevo] = nuevo_precio

            pos = self.lista_productos.index(nombre)
            self.lista_productos[pos] = nuevo

            if nombre in self.productosElegidos:
                cantidad = self.productosElegidos.pop(nombre)
                self.productosElegidos[nuevo] = cantidad

            ventana.destroy()
            self.actualizar_tablas()

        def eliminar():
            if messagebox.askyesno(
                "Confirmar eliminación",
                f"¿Eliminar '{nombre}' del catálogo?"
            ):
                productos.pop(nombre, None)

                if nombre in self.lista_productos:
                    self.lista_productos.remove(nombre)

                self.productosElegidos.pop(nombre, None)
                ventana.destroy()
                self.actualizar_tablas()

        acciones = tk.Frame(ventana, bg=self.panel)
        acciones.pack(fill="x", padx=18, pady=18)

        self.crear_boton(
            acciones, "Guardar cambios", guardar
        ).pack(side="left")

        self.crear_boton(
            acciones, "Eliminar", eliminar, self.red
        ).pack(side="left", padx=7)

    # -------------------------- GESTIÓN DE VENDEDORES --------------------------

    def ventana_vendedores(self):
        ventana = tk.Toplevel(self.root)
        ventana.title("Administrar vendedores")
        ventana.geometry("480x420")
        ventana.configure(bg=self.bg)
        ventana.transient(self.root)

        tk.Label(
            ventana, text="EQUIPO DE VENDEDORES",
            bg=self.bg, fg=self.text,
            font=("Segoe UI", 14, "bold")
        ).pack(pady=(18, 10))

        lista = tk.Listbox(
            ventana, bg=self.panel2, fg=self.text,
            selectbackground=self.accent, relief="flat",
            font=("Segoe UI", 10), height=10
        )
        lista.pack(fill="both", expand=True, padx=18, pady=8)

        def refrescar():
            lista.delete(0, "end")

            for v in vendedores:
                exp = f" — {v['experiencia']}" if v["experiencia"] else ""
                lista.insert("end", v["nombre"] + exp)

        def agregar():
            nombre = simpledialog.askstring(
                "Nuevo vendedor", "Nombre completo:", parent=ventana
            )

            if nombre is None:
                return

            nombre = nombre.strip()

            if not nombre:
                messagebox.showwarning(
                    "Dato inválido", "El nombre no puede estar vacío."
                )
                return

            if any(v["nombre"].lower() == nombre.lower() for v in vendedores):
                messagebox.showwarning(
                    "Duplicado", "Ese vendedor ya está registrado."
                )
                return

            experiencia = simpledialog.askstring(
                "Experiencia", "Experiencia (opcional):", parent=ventana
            ) or ""

            vendedores.append({
                "nombre": nombre,
                "experiencia": experiencia.strip()
            })

            refrescar()
            self.actualizar_vendedores_combo()

        def editar():
            seleccion = lista.curselection()

            if not seleccion:
                messagebox.showinfo(
                    "Selecciona un vendedor", "Selecciona un vendedor."
                )
                return

            vendedor = vendedores[seleccion[0]]

            nuevo = simpledialog.askstring(
                "Editar vendedor", "Nombre:",
                initialvalue=vendedor["nombre"], parent=ventana
            )

            if nuevo is None:
                return

            nuevo = nuevo.strip()

            if not nuevo:
                messagebox.showwarning(
                    "Dato inválido", "El nombre no puede estar vacío."
                )
                return

            if any(
                v["nombre"].lower() == nuevo.lower() and v is not vendedor
                for v in vendedores
            ):
                messagebox.showwarning(
                    "Duplicado", "Ya existe otro vendedor con ese nombre."
                )
                return

            vendedor["nombre"] = nuevo

            exp = simpledialog.askstring(
                "Experiencia", "Experiencia:",
                initialvalue=vendedor["experiencia"], parent=ventana
            )

            if exp is not None:
                vendedor["experiencia"] = exp.strip()

            refrescar()
            self.actualizar_vendedores_combo()

        def eliminar():
            seleccion = lista.curselection()

            if not seleccion:
                messagebox.showinfo(
                    "Selecciona un vendedor", "Selecciona un vendedor."
                )
                return

            vendedor = vendedores[seleccion[0]]

            if messagebox.askyesno(
                "Confirmar", f"¿Eliminar a {vendedor['nombre']}?"
            ):
                vendedores.remove(vendedor)
                refrescar()
                self.actualizar_vendedores_combo()

        botones = tk.Frame(ventana, bg=self.bg)
        botones.pack(fill="x", padx=18, pady=12)

        self.crear_boton(
            botones, "＋ Agregar", agregar
        ).pack(side="left")

        self.crear_boton(
            botones, "Editar", editar, self.panel2
        ).pack(side="left", padx=6)

        self.crear_boton(
            botones, "Eliminar", eliminar, self.red
        ).pack(side="left")

        refrescar()

    def actualizar_vendedores_combo(self):
        self.vendedor_combo["values"] = [
            v["nombre"] for v in vendedores
        ]

        if self.vendedor_var.get() not in self.vendedor_combo["values"]:
            self.vendedor_var.set(
                vendedores[0]["nombre"] if vendedores else ""
            )

    # ------------------------------- COBRO -------------------------------------

    def pedir_precio(self, titulo):
        while True:
            valor = simpledialog.askstring(
                titulo, "Ingresa el precio:", parent=self.root
            )

            if valor is None:
                return None

            try:
                precio = float(valor)

                if precio <= 0:
                    raise ValueError

                return precio

            except ValueError:
                messagebox.showerror(
                    "Precio inválido",
                    "Ingresa un precio numérico mayor a cero."
                )

    def limpiar_venta(self):
        if not messagebox.askyesno(
            "Limpiar venta",
            "¿Deseas quitar todos los artículos de esta venta?"
        ):
            return

        self.consolasElegidas.clear()
        self.productosElegidos.clear()
        self.cliente_var.set("")
        self.actualizar_tablas()

    def confirmar_compra(self):
        cliente = self.cliente_var.get().strip()
        vendedor = self.vendedor_var.get().strip()

        if not cliente:
            messagebox.showwarning(
                "Falta el cliente", "Ingresa el nombre del cliente."
            )
            return

        if not vendedor:
            messagebox.showwarning(
                "Falta el vendedor", "Selecciona un vendedor."
            )
            return

        ticket, totalConsolas = calcularTicket(self.consolasElegidas)
        totalProductos = calcularTotalProductos(self.productosElegidos)
        totalGeneral = totalConsolas + totalProductos

        if totalGeneral <= 0:
            messagebox.showinfo(
                "Venta vacía",
                "No se seleccionó ninguna consola o producto. Venta finalizada."
            )
            return

        resumen = (
            f"Cliente: {cliente}\n"
            f"Vendedor: {vendedor}\n\n"
            f"Subtotal consolas: ${totalConsolas:,.2f}\n"
            f"Subtotal productos: ${totalProductos:,.2f}\n"
            f"TOTAL: ${totalGeneral:,.2f}\n\n"
            "¿Deseas confirmar la compra?"
        )

        if not messagebox.askyesno("Resumen previo de compra", resumen):
            return

        self.ventana_pago(
            cliente, vendedor, ticket,
            totalConsolas, totalProductos, totalGeneral
        )

    # -------------------------- VENTANA DE PAGO --------------------------------

    def ventana_pago(self, cliente, vendedor, ticket, totalConsolas,
                     totalProductos, totalPagar):

        ventana = tk.Toplevel(self.root)
        ventana.title("Procesar pago")
        ventana.configure(bg=self.bg)
        ventana.resizable(False, False)
        ventana.transient(self.root)
        ventana.grab_set()

        tk.Label(
            ventana, text="TOTAL A PAGAR",
            bg=self.bg, fg=self.muted,
            font=("Segoe UI", 10, "bold")
        ).pack(padx=30, pady=(22, 2))

        tk.Label(
            ventana, text=f"${totalPagar:,.2f}",
            bg=self.bg, fg=self.green,
            font=("Segoe UI", 27, "bold")
        ).pack(padx=30, pady=(0, 18))

        metodo = tk.StringVar(value="1")

        tarjeta = tk.Frame(
            ventana, bg=self.panel, padx=20, pady=16
        )
        tarjeta.pack(fill="x", padx=20)

        tk.Label(
            tarjeta, text="Método de pago",
            bg=self.panel, fg=self.text,
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w")

        tk.Radiobutton(
            tarjeta, text="Efectivo",
            variable=metodo, value="1",
            bg=self.panel, fg=self.text,
            selectcolor=self.panel2,
            activebackground=self.panel,
            activeforeground=self.text,
            command=lambda: actualizar_campos()
        ).pack(anchor="w", pady=(8, 2))

        tk.Radiobutton(
            tarjeta, text="Tarjeta de crédito / débito",
            variable=metodo, value="2",
            bg=self.panel, fg=self.text,
            selectcolor=self.panel2,
            activebackground=self.panel,
            activeforeground=self.text,
            command=lambda: actualizar_campos()
        ).pack(anchor="w")

        tk.Label(
            tarjeta, text="Monto recibido",
            bg=self.panel, fg=self.muted
        ).pack(anchor="w", pady=(15, 4))

        monto_var = tk.StringVar()

        entrada = tk.Entry(
            tarjeta, textvariable=monto_var,
            bg=self.panel2, fg=self.text,
            insertbackground=self.text,
            relief="flat", font=("Segoe UI", 12)
        )
        entrada.pack(fill="x", ipady=8)

        cambio_var = tk.StringVar(value="Cambio: $0.00")

        tk.Label(
            tarjeta, textvariable=cambio_var,
            bg=self.panel, fg=self.green,
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", pady=(10, 0))

        def actualizar_campos():
            if metodo.get() == "2":
                monto_var.set(f"{totalPagar:.2f}")
                entrada.configure(state="disabled")
                cambio_var.set("Cambio: $0.00")
            else:
                entrada.configure(state="normal")
                monto_var.set("")
                cambio_var.set("Cambio: —")

        def calcular_cambio(*args):
            if metodo.get() == "1":
                try:
                    recibido = float(monto_var.get())

                    if recibido >= totalPagar:
                        cambio_var.set(
                            f"Cambio: ${recibido - totalPagar:,.2f}"
                        )
                    else:
                        cambio_var.set("Monto insuficiente")

                except ValueError:
                    cambio_var.set("Cambio: —")

        monto_var.trace_add("write", calcular_cambio)
        actualizar_campos()

        def procesar():
            if metodo.get() == "1":
                try:
                    monto = float(monto_var.get())

                    if monto < totalPagar or monto <= 0:
                        messagebox.showerror(
                            "Pago insuficiente",
                            f"El monto debe ser igual o mayor a ${totalPagar:,.2f}.",
                            parent=ventana
                        )
                        return

                except ValueError:
                    messagebox.showerror(
                        "Monto inválido",
                        "Ingresa un monto válido.",
                        parent=ventana
                    )
                    return

                cambio = monto - totalPagar
                pago = 1

            else:
                monto = totalPagar
                cambio = 0.0
                pago = 2

            # Copia de los productos para conservar los datos del ticket.
            productos_ticket = self.productosElegidos.copy()

            try:
                nombre_archivo = self.generar_ticket(
                    cliente,
                    vendedor,
                    ticket,
                    productos_ticket,
                    totalConsolas,
                    totalProductos,
                    totalPagar,
                    pago,
                    monto,
                    cambio
                )

                # Si se cancela el guardado, se conserva la venta.
                if nombre_archivo is None:
                    return

            except Exception as error:
                messagebox.showerror(
                    "Error al generar el ticket",
                    f"No se pudo guardar el ticket.\n\nDetalle: {error}",
                    parent=ventana
                )
                return

            # Limpiar solamente después de guardar el ticket.
            ventana.destroy()

            messagebox.showinfo(
                "Compra completada",
                f"¡Pago registrado correctamente!\n\n"
                f"Ticket guardado en:\n{nombre_archivo}",
                parent=self.root
            )

            self.consolasElegidas.clear()
            self.productosElegidos.clear()
            self.cliente_var.set("")
            self.actualizar_tablas()

        self.crear_boton(
            ventana,
            "CONFIRMAR PAGO Y GENERAR TICKET",
            procesar,
            self.green
        ).pack(fill="x", padx=20, pady=18)

    # ---------------------------- GENERAR TICKET -------------------------------

    def generar_ticket(self, cliente, vendedor, ticket, productos_ticket,
                       totalConsolas, totalProductos, totalPagar,
                       pago, monto_pagado, cambio):

        fechaActual = datetime.datetime.now().strftime(
            "%Y-%m-%d_%H-%M-%S"
        )

        nombre_seguro = "_".join(cliente.split())
        nombreArchivo = f"ticket_{nombre_seguro}_{fechaActual}.txt"

        ruta_archivo = filedialog.asksaveasfilename(
            parent=self.root,
            title="Guardar ticket de compra",
            initialfile=nombreArchivo,
            defaultextension=".txt",
            filetypes=[
                ("Archivo de texto", "*.txt"),
                ("Todos los archivos", "*.*")
            ]
        )

        if not ruta_archivo:
            return None

        with open(ruta_archivo, "w", encoding="utf-8") as f:
            f.write("=============================================\n")
            f.write("             TICKET DE COMPRA                \n")
            f.write("=============================================\n")
            f.write(f"Cliente:   {cliente}\n")
            f.write(f"Atendió:   {vendedor}\n")
            f.write(
                f"Fecha:     {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n"
            )
            f.write("---------------------------------------------\n")

            f.write("CONSOLAS:\n")

            if ticket:
                for concepto, precio in ticket:
                    f.write(f" • {concepto:<30} ${precio:.2f}\n")
            else:
                f.write(" • Sin consolas\n")

            f.write("\nPRODUCTOS:\n")

            if productos_ticket:
                for nombre, cantidad in productos_ticket.items():
                    subtotal_item = productos[nombre] * cantidad
                    f.write(
                        f" • {cantidad}x {nombre:<27} ${subtotal_item:.2f}\n"
                    )
            else:
                f.write(" • Sin productos\n")

            f.write("---------------------------------------------\n")
            f.write(
                f"Subtotal Consolas:                 ${totalConsolas:.2f}\n"
            )
            f.write(
                f"Subtotal Productos:                ${totalProductos:.2f}\n"
            )
            f.write(
                f"TOTAL A PAGAR:                     ${totalPagar:.2f}\n"
            )
            f.write(
                f"Tipo de pago:                      {'Efectivo' if pago == 1 else 'Tarjeta'}\n"
            )
            f.write(
                f"Monto pagado:                      ${monto_pagado:.2f}\n"
            )
            f.write(
                f"Cambio a devolver:                 ${cambio:.2f}\n"
            )
            f.write("=============================================\n")

        return str(Path(ruta_archivo).resolve())


# ------------------------------------------------------------------------------
# 4. EJECUCIÓN
# ------------------------------------------------------------------------------

if __name__ == "__main__":
    ventana = tk.Tk()
    app = ComercializadoraApp(ventana)
    ventana.mainloop()
