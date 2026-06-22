#maquina_expendedora.py
import time
from producto import Producto
from gestor_archivo import GestorArchivo
from repositorio_github import RepositorioGitHub


class MaquinaExpendedora :
    """
    Clase principal que coordina los módulos de Catálogo, Venta, Restock y Reporte.
    Eficiencia: Se utiliza un diccionario (__productos) para el inventario, permitiendo
    búsquedas y accesos directos por coordenada en tiempo constante O(1).
    """
    def __init__(self) :
        self.__gestor_local = GestorArchivo()
        self.__repositorio_web = RepositorioGitHub()
        self.__productos = {}
        self.__ultimo_stock_rs = self.__gestor_local.cargar_ultimo_restock()
        self.__inicializar_maquina() #al encender el sistema, se ejecutan la carga de datos iniciales
    
    # Enciende la maquina
    def __inicializar_maquina(self) :
        """
        Carga el inventario local y sincroniza tarjetas/precios desde internet.
        Si internet falla, utiliza de forma inteligente el archivo del último uso de la máquina.
        Eficiencia: O(N) para la carga y actualización de los productos iniciales.
        """
        # PRIMERO. Carga los datos iniciales y sincroniza precios y clientes desde internet
        productos_locales = self.__gestor_local.cargar_inventario_local()
        for p in productos_locales :
            objeto_producto = Producto(p["cod"], p["nombre"], p["precio"], p["cantidad"], p["despedida"])
            self.__productos[p["cod"]] = objeto_producto

        # SEGUNDO. Intenta descargar los precios desde GitHub
        productos_web = self.__repositorio_web.descargar_productos()
        if productos_web :
            for p_web in productos_web :
                nombre_web = p_web.get("cod")
                nuevo_precio = p_web.get("precio")
                nombre_largo = p_web.get("prod")
                nueva_despedida = p_web.get("despedida")

                for producto_objeto in self.__productos.values() :
                    if producto_objeto.get_codigo_corto() == nombre_web :
                        if nuevo_precio is not None :
                            producto_objeto.set_precio(float(nuevo_precio))
                        
                        if nombre_largo is not None :
                            producto_objeto.set_nombre_largo(nombre_largo)
                        
                        if nueva_despedida is not None :
                            producto_objeto.set_despedida(nueva_despedida)
                
            self.__gestor_local.actualizar_inventario_completo(self.__productos)


        # TERCERO. Descarga la base de datos de clientes y tarjetas desde la API
        time.sleep(0.5)
        print("🌐 Actualizando base de datos...")
        clientes_nube = self.__repositorio_web.descargar_clientes()

        if clientes_nube :
            time.sleep(0.5)
            print("✅ ¡Conexión exitosa!")

            # Iniciamos nuestro diccionario local
            self.__clientes_locales = {}

            # Convertimos la lista de la nube en un diccionario que utilizara el sistema 
            for c_nube in clientes_nube:
                hash_key = c_nube.get("id")
                saldo_valor = float(c_nube.get("saldo", 0.0))
                if hash_key:
                    self.__clientes_locales[hash_key] = {
                    "saldo": saldo_valor
                    }

            # Le pasamos el diccionario creado al gestor de archivos
            self.__gestor_local.guardar_clientes_almacenados(self.__clientes_locales)

        else :
            time.sleep(1)
            print("\n⚠️ No se pudo conectar a internet. Se mantendrán los saldos de la ultima conexion.")
        
        # CUARTO. Cargar el archivo de almacenamiento de las tarjetas. (Haya o no internet, la maquina solo utilizara el 
        # archivo local para descontar los saldos)
        self.__clientes_locales = self.__gestor_local.cargar_clientes_almacenados()

    # Muestra el catalogo en pantalla
    def mostrar_catalogo(self):
        """
        Dibuja el catálogo en pantalla en forma de matriz.
        Eficiencia: O(N) donde N es la cantidad de productos, para extraer y ordenar los índices.
        """
        time.sleep(0.5)
        print("\n" + "="*34 + " C A T Á L O G O " + "="*34)
        columnas = []
        filas = []

        # Recorremos todas las coordenadas que existen en el diccionario
        for coordenada in self.__productos.keys():
            letra = coordenada[0]
            numero = coordenada[1:]

            if letra not in columnas:
                columnas.append(letra)

            if numero not in filas:
                filas.append(numero)

        # Ordenamos las listas
        columnas.sort()
        filas.sort()

        # 1. Imprimir la fila superior con las letras de columnas
        print("    ", end="")
        for col in columnas:
            print(f"    {col}   ", end="")
        
        # Línea divisoria superior ajustada dinámicamente al tamaño exacto
        linea_separadora = "\n   +" + "-------+" * len(columnas)
        print(linea_separadora)

        # 2. Recorrer la cuadrícula según lo que hay en el inventario
        for fila in filas:
            print(f"{fila}  |", end="")
            for col in columnas:
                coord = f"{col}{fila}"

                # Verificamos stock y existencia
                if coord in self.__productos and self.__productos[coord].get_cantidad() > 0:
                    nombre = self.__productos[coord].get_codigo_corto()
                    nombre_formateado = nombre[:5].ljust(5)
                    print(f" {nombre_formateado} |", end="")
                else:
                    # Espacio en blanco si se agota o si la celda está vacía
                    print("       |", end="")
            
            # Imprime la línea divisoria debajo de cada fila de productos
            print(linea_separadora)

    # Encargada de procesar la compra y todo lo relacionado a el proceso
    def procesar_compra(self, coordenada: str):
            """
            Realiza todo el proceso de la compra, busqueda de coordenada, precio, pide tarjeta, busca el saldo, 
            descuenta y actualiza el inventario y saldo de los cleintes
            Eficiencia: Búsqueda de coordenadas en O(1) y verificación de usuario en O(1).
            """
            
            # Si no encuentra la coordenada
            if coordenada not in self.__productos:
                time.sleep(1)
                print("❌ Coordenada vacía.")
                return

            producto = self.__productos[coordenada]
            # Si el producto esta agotado (selecciona celda vacia)
            if producto.get_cantidad() <= 0:
                time.sleep(1)
                print("😾 El producto seleccionado se encuentra agotado.")
                return

            # Muestra el nombre completo y precio del producto
            time.sleep(0.75)
            print(f"💰 Precio de '{producto.get_nombre_largo()}': ${producto.get_precio()}")

            # Pide el numero de tarjeta
            time.sleep(0.5)
            tarjeta_ingresada = input("💳 Ingrese el numero de su tarjeta prepagada: ").strip()
            
            # Si no ingresa nasa
            if not tarjeta_ingresada :
                print("⚠️ Operación cancelada por ausencia de tarjeta. Volviendo al catálogo.")
                time.sleep(1)
                return
            
            # DICCIONARIO DE TARJETAS 
            equivalencias_tarjetas = {
            "1234567890": "971972920886152672",
            "9876543210": "868325932658092573",
            "1223334444": "5045008721928864229",
            "4444333221": "4352731616153219794",  
            "1010101010": "4414288896857671194"
            }
            

            # Utiliza el numero de la tarjeta como key para buscar el id del cliente
            hash_ingresado = equivalencias_tarjetas.get(tarjeta_ingresada)
            cliente_encontrado = None
            
            # Si lo encuentra
            if hash_ingresado in self.__clientes_locales:
                cliente_encontrado = self.__clientes_locales[hash_ingresado]

            # Si no lo encuentra
            if not cliente_encontrado:
                time.sleep(0.5)
                print("❌ Tarjeta no registrada o inválida. Venta rechazada.")
                time.sleep(1)
                return

            # Asigna el saldo encontrado
            saldo_actual = float(cliente_encontrado["saldo"])

            # Si el saldo es insuficiente
            if saldo_actual < producto.get_precio():
                time.sleep(0.5)
                print("❌ Transacción declinada: Fondos insuficientes.")
                time.sleep(1)
                return
            
            #  si el saldo es suficiente pide confirmacion de venta
            time.sleep(0.5)
            confirmar = input(f"❓ ¿Confirma la compra de '{producto.get_nombre_largo()}' por ${producto.get_precio()}? (SI / NO): ").strip().upper()
            
            # Si no confirma la venta
            if confirmar != "SI":
                time.sleep(1)
                print("❌ Venta cancelada por el usuario.")
                time.sleep(1)
                return

            # Si confirma la venta, modifica saldos e inventario
            nuevo_saldo = saldo_actual - producto.get_precio()
            cliente_encontrado["saldo"] = nuevo_saldo

            # Actualiza el stock
            producto.set_cantidad(producto.get_cantidad() - 1)

            # Sincroniza el inventario y guardar la venta en el reporte
            self.__gestor_local.registrar_venta(hash_ingresado, coordenada, producto.get_precio())
            self.__gestor_local.actualizar_inventario_completo(self.__productos)

            # Actualizamos el saldo nuevo de cada cliente en el archivo local
            self.__gestor_local.guardar_clientes_almacenados(self.__clientes_locales)

            print("\n💳 Conectando con nuestro sistema...")
            time.sleep(0.5)
            print(f"\n📦 Buscando su producto...")
            time.sleep(0.5)
            print(f"\n Compra exitosa!!")
            time.sleep(0.5)
            print(f"\n💬 \"{producto.get_despedida()}\"")
            time.sleep(0.5)
            print(f"\n💳 Saldo remanente en su tarjeta: ${nuevo_saldo:.2f}")
            time.sleep(0.5)

            input("\n⌨️ Presione ENTER para regresar al menú principal...")

    # Encargado de almacenar la informacion de cada restock por producto
    def realizar_restock(self) :
        """
        Módulo de Restock, presenta el menu para actualizar stock o cambiar algun producto.
        Si actualiza el stock, almacena la informacion en el archivo de restock
        Si cambia algun producto, obliga a generar un reporte final y borra los datos previos de las ventas con el prodcuto anterior 
        para que no haya error en los reportes.
        """
        print("\n 🔧 --- MÓDULO DE RECONFIGURACIÓN Y RESTOCK ---")
        print("\n1 -> Actualizar existencia de inventario")
        print("2 -> Cambiar producto de la celda")
        opcion = input("\nSeleccione una opción: ").strip()

        if opcion not in ["1", "2"]:
            print("❌ Opción inválida.")
            time.sleep(2)
            return
        
        time.sleep(1)
        coordenada = input("\n👉Introduce la coordenada de la celda que quieres cambiar: ").strip().upper()

        # Opcion de actualizar existencia
        if opcion == "1" :
            # Si no encuentra la coordenada
            if coordenada not in self.__productos:
                time.sleep(0.5)
                print("❌ Esa coordenada no existe actualmente en la matriz")
                time.sleep(1)
                return
            
            # Bucle continuo hasta que ingrese una coordenada valida
            while True :
                time.sleep(1)
                # Indica la cantidad actual del producto que quiere actualizar
                print(f"\n📱 Cantidad actual de '{self.__productos[coordenada].get_nombre_largo()}': {self.__productos[coordenada].get_cantidad()} unidades")
                entrada = input("\n👉Ingrese la nueva cantidad en existencia: ")

                # .isdigit() da True solo si son números (evita que entren letras o signos menos)
                if not entrada.isdigit() :
                    time.sleep(0.5)
                    print("\n❌ Error de entrada: Debe ingresar un número entero válido (No se permiten letras ni números negativos).")
                    continue
                nueva_cant = int(entrada)
                break

            # Guarda los datos actualizados
            self.__productos[coordenada].set_cantidad(nueva_cant)
            self.__ultimo_stock_rs[coordenada] = nueva_cant
            self.__gestor_local.guardar_ultimo_restock(self.__ultimo_stock_rs)
            time.sleep(0.5)
            print(f"\n✅ Existencia de {self.__productos[coordenada].get_nombre_largo()} ajustada a {nueva_cant} unidades.")
       
        # Opcion de cambiar producto de una celda
        elif opcion == "2" :
            #ENTRADA DEL NUEVO NOMBRE Y CODIGO DEL PRODUCTO
            time.sleep(1)
            nuevo_codigo = input("\n👉 Ingrese el nuevo codigo del producto (Máx 5 letras): ").strip()
            time.sleep(0.5)
            nuevo_nombre_largo = input("👉 Ingresa el nombre completo del producto nuevo: ").strip()
               
            # VALIDACION DEL PRECIO
            while True : 
                time.sleep(0.5)
                entrada_precio = input("👉 Ingresa el precio del producto: ").strip()
                
                #validamos los digitos
                if not entrada_precio.replace("." , "" , 1).isdigit() :
                    time.sleep(0.5)
                    print("\n❌ Error de precio. Ingresa solo numeros y el punto decimal")
                    continue
                
                # Guarda el nuevo precio
                nuevo_precio = float(entrada_precio)
                break

            # VALIDACION DE LA CANTIDAD INGRESADA
            while True:
                time.sleep(0.5)
                entrada_cant = input("👉 Ingrese la cantidad inicial del nuevo producto: ").strip()
                    
                if not entrada_cant.isdigit():
                    time.sleep(1)
                    print("\n❌ Error de cantidad. Ingresar solo el numero entero.")
                    continue

                # Guarda la nueva cantidad del producto
                nueva_cant = int(entrada_cant)
                break

            # Validacion del mensaje de despedida
            nueva_despedida = input("👉 Ingresa la frase de despedida del nuevo producto: ").strip()

            # Creacion del objeto con los datos ingrsados
            self.__productos[coordenada] = Producto(coordenada, nuevo_codigo, nuevo_precio, nueva_cant, nueva_despedida)

            # Asignamos el nombre largo
            self.__productos[coordenada].set_nombre_largo(nuevo_nombre_largo)

            time.sleep(0.5)
            print(f"\n⚙️ Procesando cambios en la celda {coordenada}...")
            time.sleep(0.5)
            print(f"✅ Celda {coordenada} configurada exitosamente con el producto '{nuevo_nombre_largo}'.")
        
        # Actualiza el inventario con el nuevo producto
        self.__gestor_local.actualizar_inventario_completo(self.__productos)

        # Si se cambia un producto, se obliga a generar reporte final y borra los datos registrados de ventas para evitar 
        # errores por el cambio de producto
        time.sleep(0.5)
        while True:
            confirmar = input("\n⚠️ Has cambiado un producto, debes generar un reporte final de ventas. Ingresa RP para generarlo: ").strip().upper()
            
            if confirmar == "RP":
                self.__gestor_local.mostrar_reporte_ventas(self.__ultimo_stock_rs, self.__productos, limpiar=True)
                break
            else:
                time.sleep(0.5)
                print("❌ Error. Genera el reporte final ahora.")
                time.sleep(0.5)
    
    # Genera los reportes de ventas de la maquina
    def generar_reporte(self):
        """
        Presenta el menu de opciones de los dos reportes posibles, uno conservando el registro de ventas, y otro eliminandolo
        """
        print("\n 🔧 --- MÓDULO DE REPORTES ---")
        print("\n1 -> Generar reporte rutinario (mantiene el registro de ventas)")
        print("2 -> Generar repote final (borra el registro de ventas)")
        opcion = input("\n👉 Seleccione una opción: ").strip()

        if opcion not in ["1", "2"]:
            time.sleep(0.5)
            print("\n❌ Opción inválida.")
            time.sleep(2)
            return
        
        if opcion == "1" :
            self.__gestor_local.mostrar_reporte_ventas(self.__ultimo_stock_rs, self.__productos, limpiar = False)
        elif opcion == "2" :
            self.__gestor_local.mostrar_reporte_ventas(self.__ultimo_stock_rs, self.__productos, limpiar = True)