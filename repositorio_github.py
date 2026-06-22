# repositorio_github.py

import requests

class RepositorioGitHub :
    """
    Esta clase se encarga de conectarse a internet y descargar los datos de los productos y los clientes
    """
    def __init__(self) :
     # Guardamos la URL directa en formato RAW del repositorio utilizado  
        self.__url_productos = "https://raw.githubusercontent.com/FernandoSapient/BPTSP05_2526-3/main/productos.json"
        self.__url_clientes = "https://raw.githubusercontent.com/FernandoSapient/BPTSP05_2526-3/main/clientes.json"

    # Para descargar los productos
    def descargar_productos(self) -> list :
        """
        Descarga la informacion del repositorio, confirma conexion a la red y actualiza la informacion. Si no hay
        conexion, mantiene el inventario guardado localmente. Guarda los productos en una lista.
        """
        lista_productos = []
        print("🌐 Conectando a la red...")
        respuesta = requests.get(self.__url_productos)
        if respuesta.status_code == 200 :
            lista_productos = respuesta.json()
            print("✅ Precios de catálogo actualizados con éxito.")
        else :
            print("⚠️ Servidor sin conexion. Se mantendrán los precios locales.")
        return lista_productos
    
    # Para descargar los clientes aceptados
    def descargar_clientes(self) -> list :
        """
        Se encarga de descargar los clientes y sus saldos cada vez que se inicia la maquina
        Guarda los clientes en una lista
        """
        lista_clientes = []
        respuesta = requests.get(self.__url_clientes)
        if respuesta.status_code == 200 :
            lista_clientes = respuesta.json()
        return lista_clientes
    
    

