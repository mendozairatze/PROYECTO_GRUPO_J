# main.py

import time
from maquina_expendedora import MaquinaExpendedora

def main():
    """
    Punto de entrada principal del programa.
    Muestra el catálogo y presenta el menú de opciones
    """
    # Instanciamos el objeto principal y carga automáticamente la base de datos (Online/Offline)
    maquina = MaquinaExpendedora()
    print("\n" + "="*84)
    print("\n" + "_"*16 + " 📱 ¡BIENVENIDO A TU MAQUINA EXPENDEDORA FAVORITA 📱 " + "_"*16)
    time.sleep(0.5)

    while True:
        # 1. Mostrar el catálogo dinámico en la parte superior
        maquina.mostrar_catalogo()
        
        # 2. Desplegar el nuevo menú interactivo solicitado
        time.sleep(0.5)
        print("\n" + "="*33 + " MENÚ DE OPCIONES " + "="*33)
        print("  1     -> Realizar compra")
        print("  RP    -> Generar reporte")
        print("  RS    -> Realizar restock")
        print("  SALIR -> Apagar el sistema de la máquina")
        print("="*84)
        
        # Capturamos la acción del usuario
        opcion = input("\n👉 Seleccione una opción: ").strip().upper()
        
        # Opción para apagar la máquina
        if opcion == "SALIR":
            time.sleep(0.5)
            print("\n🔌 Apagando sistema... ¡Hasta luego!")
            break
            
        # Opción 1: Iniciar el proceso de compra
        elif opcion == "1":
            time.sleep(0.5)
            coordenada = input("\n👉 Ingrese la coordenada del producto que desea comprar (Ej: A1, B1): ").strip().upper()
            if coordenada == "":
                time.sleep(0.5)
                print("\n⚠️ Coordenada vacía. Volviendo al menú principal.")
            else:
                maquina.procesar_compra(coordenada)
            
        # Opción RP: Módulo de Reportes Financieros
        elif opcion == "RP":
            time.sleep(1)
            maquina.generar_reporte()
            
        # Opción RS: Módulo de Restock y Configuración
        elif opcion == "RS":
            time.sleep(1)
            maquina.realizar_restock()
            
        # Validación por si presionan Enter sin escribir nada en el menú principal
        elif opcion == "":
            time.sleep(0.5)
            print("⚠️ Entrada vacía. Por favor, seleccione una opción válida (1, RP, RS o SALIR).")
            
        # Captura cualquier comando o número que no esté en el menú
        else:
            time.sleep(0.5)
            print("❌ Opción inválida. Por favor, intente de nuevo.")

if __name__ == "__main__":
    main()
    
    