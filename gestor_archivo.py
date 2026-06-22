# gestor_archivo.py
import time

class GestorArchivo :
    """
    Clase que se encarga de administrar los archivos locales del proyecto
    Lee, carga y almacena los datos ademas de generar los archivos necesarios
    """
    def __init__(self) : 
        self.__archivo_inventario = "inventario.txt"
        self.__archivo_ventas = "ventas.txt"
        self.__archivo_clientes_almacenados = "clientes_almacenados.txt"
        self.__archivo_ultimo_restock = "ultimo_restock.txt"
        
    # Carga de los productos  
    def cargar_inventario_local(self) -> list :
        """
        Lee el inventario local y carga los productos iniciales. 
        Los guarda en una lista que luego sera recorrida para la lectura de los 
        atributos de cada producto.
        Eficiencia: O(N) donde N es el número de líneas/productos en el inventario.
        """
        lista_productos = []
        
        #Abrimos el archivo de inventario
        archivo = open(self.__archivo_inventario, "r" , encoding = "utf-8")
        lineas = archivo.readlines()
        archivo.close()

        # Leemos el archivo
        for linea in lineas:
            partes = linea.strip().split(",")

            # Guardamos la lectura en el dict
            if len(partes) >= 5 :
                producto_dicc = {
                   "cod": partes[0].strip(),         
                    "nombre": partes[1].strip(),      
                    "precio": float(partes[2].strip()), 
                    "cantidad": int(partes[3].strip()), 
                    "despedida": partes[4].strip()    
                }
                lista_productos.append(producto_dicc)
        
        return lista_productos
    
    # Actualizacion de los datos del inventario segun los cambios que se realicen dentro de la maquina
    def actualizar_inventario_completo(self, diccionario_productos: dict) :
        """
        Sobreescribe el archivo inventario.txt con el estado actual de los productos.
        Eficiencia: O(P) donde P es la cantidad total de productos en la máquina.
        """
        archivo = open(self.__archivo_inventario, "w" , encoding = "utf-8") 
        
        for producto in diccionario_productos.values():
            # Extraemos los datos usando la interfaz del objeto Producto
            linea = f"{producto.get_coordenada()},{producto.get_codigo_corto()},{producto.get_precio()},{producto.get_cantidad()},{producto.get_despedida()}\n"
            archivo.write(linea)

        archivo.close()

    # Registro de las ventas realizadas
    def registrar_venta(self, hash_tarjeta: str, coordenada: str, monto: float) :
        """
        Guarda de forma de cada transacción en el archivo de reporte de ventas.
        Eficiencia: O(1) gracias al modo de apertura 'append' (a).
        """
        archivo = open(self.__archivo_ventas, "a", encoding = "utf-8")
        archivo.write(f"{hash_tarjeta},{coordenada},{monto}\n")
        archivo.close()

    # Lectura del archivo de clientes descargado
    def cargar_clientes_almacenados(self):
        """
        Lee clientes_almacenados.txt y crea el diccionario usando el hash como llave
        """
        diccionario_tarjetas = {}
        
        archivo = open(self.__archivo_clientes_almacenados, "r", encoding="utf-8")
        lineas = archivo.readlines()
        archivo.close()
        
        for linea in lineas:
            partes = linea.strip().split(",")
            if len(partes) >= 2:
                hash_key = partes[0].strip()       # El hash/id de la tarjeta
                saldo_valor = float(partes[1].strip()) # El saldo asignado
                
                # Indexamos por el hash para que la máquina lo encuentre al digitarlo
                diccionario_tarjetas[hash_key] = {
                    "saldo": saldo_valor
                }
        
        return diccionario_tarjetas

    # Almacenamiento de las tarjetas en el archivo interno
    def guardar_clientes_almacenados(self, diccionario_clientes):
        """
        Guarda la lista de clientes con su id y saldo en clientes_almacenados.txt
        """
        archivo = open(self.__archivo_clientes_almacenados, "w", encoding="utf-8")
        
        # Recorre el diccionario de clientes y guarda el id(hash) y su saldo
        for hash_tarjeta, datos in diccionario_clientes.items():
            saldo = datos.get("saldo")
            
            if hash_tarjeta is not None and saldo is not None:
                linea = f"{hash_tarjeta},{saldo}\n"
                archivo.write(linea)
            
        archivo.close()

    # Guardado de los sctoks realizados
    def guardar_ultimo_restock(self, diccioanrio_restocks: dict) :
        """
        Sobreescribe el ultimo restock de cada producto en un archivo
        """
        archivo = open(self.__archivo_ultimo_restock, "w" , encoding = "utf-8")
        for coordenada, cantidad in diccioanrio_restocks.items() :
            archivo.write(f"{coordenada} , {cantidad} \n")
        archivo.close()

    # Carga de los datos del ultimo restock realizado
    def cargar_ultimo_restock(self) -> dict :
        #Si no existe, crea el archivo
        archivo = open(self.__archivo_ultimo_restock, "a", encoding="utf-8")
        archivo.close()

        # Crea el diccionario y lee el documento de restock 
        diccionario_restocks = {}
        archivo = open(self.__archivo_ultimo_restock, "r" , encoding = "utf-8")
        lineas = archivo.readlines()
        archivo.close()
        
        #llena el diccionario con coordenada y cantidad de cada producto
        for linea in lineas :
            partes = linea.strip().split(",")
            if len(partes) == 2 :
                coordenada = partes[0].strip()
                cantidad = int(partes[1].strip())
                diccionario_restocks[coordenada] = cantidad
        return diccionario_restocks
        
    # Elaboracion del reporte
    def mostrar_reporte_ventas(self, diccionario_restocks = None, diccionario_productos = None, limpiar = False):
        """
        Carga el inventario, lee las ventas y genera un informe físico mostrando los productos 
        vendidos con la cantidad del ultimo stock realizado.
        """
        time.sleep(1)
        print("\n" + "="*30 + " INICIANDO REPORTE DE VENTAS " + "="*30)
        
       
        # 1. Cargar el catálogo completo para cruzar códigos con nombres reales
        if diccionario_productos:

            nombres_productos = {coord: prod_obj.get_nombre_largo() for coord, prod_obj in diccionario_productos.items()}
            stock_actual_map = {coord: prod_obj.get_cantidad() for coord, prod_obj in diccionario_productos.items()}

        else:
            lista_inventario = self.cargar_inventario_local()
            nombres_productos = {prod["cod"]: prod["nombre"] for prod in lista_inventario}

            stock_actual_map = {prod["cod"]: prod["cantidad"] for prod in lista_inventario}


        # si no existe, crea el archivo
        asegurar_archivo = open(self.__archivo_ventas, "a", encoding="utf-8")
        asegurar_archivo.close()
        # 2. Leer el archivo de ventas
        archivo = open(self.__archivo_ventas, "r", encoding="utf-8")
        lineas = archivo.readlines()
        archivo.close()

        # 3. Asigna variables a cada item del reporte
        total_productos_vendidos = 0
        dinero_total_cobrado = 0.0
        conteo_por_producto = {}  
        gastos_por_usuario = {}   

        # 4. Lee línea por línea el archivo de ventas y asigna cada parte de la linea a una variable
        for linea in lineas:
            partes = linea.strip().split(",")
            if len(partes) == 3:
                id_usuario = partes[0].strip()
                codigo_prod = partes[1].strip()  
                monto_pago = float(partes[2].strip())

                # por cada linea agrega una venta
                total_productos_vendidos += 1 
                # suma el monto de cada linea 
                dinero_total_cobrado += monto_pago 
                # cuenta la cantidad de venta de cada producto
                conteo_por_producto[codigo_prod] = conteo_por_producto.get(codigo_prod, 0) + 1 
                # Cuenta la monto de ventas por cada usuario (id)
                gastos_por_usuario[id_usuario] = gastos_por_usuario.get(id_usuario, 0.0) + monto_pago

        # Si no hay ventas, presenta el informe vacio
        if total_productos_vendidos == 0:
            time.sleep(1)
            print("📭 No se hay ventas registradas.")
            time.sleep(1)
            return

        # Cuenta la cantidad todal de usuarios que utilizaron la maquina
        numero_total_usuarios = len(gastos_por_usuario)

        # 5. CREACIÓN DEL ARCHIVO DE REPORTE (.txt)
        nombre_archivo_reporte = "reporte_final_maquina.txt"
        reporte_fichero = open(nombre_archivo_reporte, "w", encoding="utf-8")

        lineas_reporte = []
        lineas_reporte.append("="*60 + "\n")
        lineas_reporte.append("          📜 REPORTE GENERAL DE LA MÁQUINA         \n")
        lineas_reporte.append("="*60 + "\n")

        lineas_reporte.append("📦 1. DESGLOSE DE PRODUCTOS VENDIDOS:\n")
        
        for cod, cant in conteo_por_producto.items():
            nombre_real = nombres_productos.get(cod, cod)
            stock_restante_actual = stock_actual_map.get(cod, 0)
            
            #Busca el ultimo restock
            if diccionario_restocks and cod in diccionario_restocks:
                ultimo_stock_colocado = diccionario_restocks[cod]

            # Si no lo encuentra, coloca la ultima carga de inventario    
            else :
                if diccionario_productos and cod in diccionario_productos :
                    cantidad_actual = diccionario_productos[cod].get_cantidad()
                    ultimo_stock_colocado = cantidad_actual + cant
                else :
                    ultimo_stock_colocado = "Sin datos"
            
            lineas_reporte.append(f"   -> [{cod}] {nombre_real}:\n")
            lineas_reporte.append(f"      Colocados en la ultima carga: {ultimo_stock_colocado} | Unidades Vendidas: {cant} | Quedan en Stock: {stock_restante_actual}\n" )

        # Items Totales generales de la máquina

        lineas_reporte.append(f"\n📊 2. NÚMERO TOTAL DE PRODUCTOS VENDIDOS: {total_productos_vendidos}\n")
        lineas_reporte.append(f"💰 3. CANTIDAD TOTAL DE DINERO COBRADO: ${dinero_total_cobrado:.2f}\n")

        lineas_reporte.append("\n💳 4. GASTO DETALLADO POR USUARIO (HASH / ID):\n")
        for usuario, dinero in gastos_por_usuario.items():
            lineas_reporte.append(f"   -> Usuario ID [{usuario}]: Gastó un total de: ${dinero:.2f}\n")

        lineas_reporte.append(f"\n👥 5. NÚMERO TOTAL DE USUARIOS QUE COMPRARON: {numero_total_usuarios}\n")
        lineas_reporte.append("\n" + "="*60 + "\n")

        reporte_fichero.writelines(lineas_reporte)
        reporte_fichero.close()

        #Para borrar el archivo
        if limpiar :
            archivo = open(self.__archivo_ventas, "w", encoding = "utf-8")
            archivo.close()
            print("🗑️ Historial de ventas vaciado exitosamente.")

        print(f"✅ ¡Reporte generado con total éxito!")
        print(f"📝 Se ha guardado el archivo '{nombre_archivo_reporte}' vinculando los restocks perfectamente.")
        print("="*60 + "\n")