# Simulador de Iteración DCU-PHVA
def simulador_dcu():
    print("Iniciando Proceso DCU (PHVA)...")
    satisfactorio = False
    while not satisfactorio:
        print("Planear: Analizando usuario y requisitos.")
        print("Hacer: Produciendo soluciones de diseño.")
        evaluacion = input("Verificar: ¿Satisface el sistema los requerimientos? (s/n): ")
        if evaluacion.lower() == 's':
            print("Actuar: Desarrollo Exitoso.")
            satisfactorio = True
        else:
            print("Actuar: Iterando el ciclo de diseño.")

simulador_dcu()
