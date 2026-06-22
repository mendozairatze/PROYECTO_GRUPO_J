# producto.py

class Producto: 
    """
    Esta clase maneja toda la informacion del producto, todos sus atributos y funciones para descargar
    y actualizar la base local desde el json
    """
    def __init__(self, coordenada: str, codigo_corto: str, precio: float, cantidad: int, despedida: str) :
        #ATRIBUTOS PRIVADOS
        self.__coordenada = coordenada
        self.__codigo_corto = codigo_corto
        self.__precio = precio
        self.__cantidad = cantidad
        self.__despedida = despedida
        self.__ultimo_stock = cantidad 
        self.__nombre_largo = codigo_corto

    # Busca la coordenada del producto
    def get_coordenada(self) -> str :
        return self.__coordenada
    
    # Busca el codigo de 5 letras de cada producto
    def get_codigo_corto(self) -> str :
        return self.__codigo_corto

    # Busca el precio del producto
    def get_precio(self) -> float :
        return self.__precio

    # Extrae el precio nuevo del JSON
    def set_precio(self, nuevo_precio: float) :
        self.__precio = nuevo_precio

    # Busca la cantidad de productos que hay en inventario
    def get_cantidad(self) -> int :
        return self.__cantidad
    
    # Registra la cantidad de producto que hay en el inventario de cada coordenada
    def set_cantidad(self, nueva_cantidad: int) :
        self.__cantidad = nueva_cantidad

    # Busca la despedida del producto
    def get_despedida(self) -> str :
        return self.__despedida

    # Actializa la despedida del producto
    def set_despedida(self, nueva_despedida: str) :
        self.__despedida = nueva_despedida
    
    # Busca la cantidad que se guardo del producto en el ultimo stock
    def get_ultimo_stock(self) -> int :
        return self.__ultimo_stock

    # Extrae el nombre largo del producto del JSON
    def set_nombre_largo(self, nombre) :
        self.__nombre_largo = nombre
    
    # Busca el nombre largo del producto
    def get_nombre_largo(self) :
        return self.__nombre_largo
    



