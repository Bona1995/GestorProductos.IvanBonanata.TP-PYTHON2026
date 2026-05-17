print("\n¡Bienvenido al sistema de gestion del emprendedor.!\nPor favor inicie sesion: ")
usuarioAdmin= "IvanBonanata"
contraseAdmin= "Practicapython2026"
while True:
    passOK=False #Centinela de cambio de estado. Permite romper el bucle ya que en el for no se puede
    for n in range (3, 0, -1): # Inicio de sesion con bucle for, se itera 3 veces y se validan los datos. 
        _usuarioIngreso= input("Nombre de usuario: ")
        _contraseIngreso= input("Contraseña: ")
        if n!=1:
            if _usuarioIngreso == usuarioAdmin:
                if _contraseIngreso == contraseAdmin:
                    passOk=True
                    print("Bienvenido!")
                    break          
                else:
                    print(f"Contraseña invalida, le quedan {n-1} intentos ")    
            else:
                print(f"Usuario inexistente, le quedan {n-1} intentos")
        else: 
            print("Se bloque su acceso, vuelva a intentar")  
    if passOk==True: # Hasta no tener un inicio de sesion exitosos no supera el bucle de ingreso.
        break         
productoLista= [] # Lista vacia para incorporar datos
tupla_productoLista= () # Tupla vacia para visualizar y buscar objetos y evitar modificaciones accidentales
while True: # Bucle iterativo hasta BREAK, permite seleccionar opciones con MATCH, vuelve si se selecciona menos de 1 o mas de 5.
    print("\n--- MENU ---")
    print("1. Agregar producto")
    print("2. Ver productos")
    print("3. Buscar producto")
    print("4. Eliminar producto")
    print("5. Salir")
    print("")
    opciones= input("Seleccione la opcion: ").strip() # Validacion de ingreso, solo numeros y sin espacios
    if not opciones.isdigit():
        print("Ingreso de opcion invalido, vuelva a intentarlo.")
        continue 
    opcion_int=int(opciones) # Casteamos el ingreso de opcion a entero para validar la opcion
    if (opcion_int<1 or opcion_int>5): # Validamos solo rangos entre 1 a 5
        print("Ingreso de opcion invalido, vuelva a intentarlo.")
        continue
    match opcion_int: #Selector de menu de opciones
        case 1: 
            print("1. Agregar producto: Indique su nombre, tipo, valor (sin centavos).\nPara salir inserte un valor vacio en nombre [enter].")
            while True:
                _productoAgregar= [] # Lista reutilizable de ingreso de nuevos productos
                _agregarNombre= input("Ingrese el nombre: ").strip().title() # Varibles reutilizables para ingreso de cada datos y tipo de productos nuevos
                _agregarTipo= input("Ingrese el tipo: ").strip().title()
                _agregarPrecio= input("Ingrese el precio: ").strip()
                if _agregarNombre== "" or _agregarTipo== "" or _agregarPrecio== "": # Validamos el ingreso de datos, si desea salir o si tipeo correctamente.
                    print(f"Finalizando carga de productos.\n....\n...\n..\n.")
                    break
                elif (_agregarNombre.isdigit()) or (_agregarNombre.isdigit()) or (not _agregarPrecio.isdigit()):
                    print("Error de tipeo, vuelva a intentarlo")    
                    continue
                else:
                    _agregarNumPrecio= int(_agregarPrecio) # Se castea la variable a int despues de corroborar la logica del dato
                    _productoAgregar.append(_agregarNombre)
                    _productoAgregar.append(_agregarTipo)
                    _productoAgregar.append(_agregarNumPrecio)# Se completa la carga de variables de la actual lista del producto nuevo
                    print(f"Se agrego {_productoAgregar} con exito a la lista de productos")
                    productoLista.append(_productoAgregar) # Agregamos el producto a la lista contenedora de productos
                    print(f"Actualmente la lista esta compuesta por {productoLista}")
                    _selector=input(f"Desea continuar con al carga de otro producto? (S/N): ").strip().lower()
                while _selector.isdigit() or (_selector!= "s" and _selector!= "n"):
                    print("Error de tipeo, solo S para continuar o N para salir ")
                    _selector=input(f"Desea continuar con al carga de otro producto? (S/N): ").strip().lower()
                if _selector=="s":
                    continue
                else:
                    print(f"Finalizando carga de productos.\n....\n...\n..\n.")
                    break
        case 2: 
            print("2. Ver productos: Aqui podra visualiar toda la lista de productos disponibles.")
            while True:               
                tupla_productoLista=[] # Lista que se usara para guardar los casteos de las listas de productos a tuplas
                for tupla in productoLista:
                    _subtupla= tupla
                    _subtupla= tuple(_subtupla)  # Casteamos en tupla las listas contenidas que se fueron agregando en la opcion 1
                    tupla_productoLista.append(_subtupla) # Incorporacion, seria la version nueva de productoLista, pero que se convertira a tupla
                tupla_productoLista= tuple(tupla_productoLista) # Convertimos al final en tupla toda la lista, fuera del bucle para que no se sobreescriba.
                print(f"Los productos son: {tupla_productoLista}, en total son {len(tupla_productoLista)} ")
                _selector=input(f"Desea continuar visualizando? (S/N): ").strip().lower()
                while _selector.isdigit() or (_selector!= "s" and _selector!= "n"):
                    print("Error de tipeo, solo S para continuar o N para salir ")
                    _selector=input(f"Desea continuar con al carga de otro producto? (S/N): ").strip().lower()
                if _selector=="s":
                    continue
                else:
                    print(f"Finalizando carga de productos.\n....\n...\n..\n.")
                    break
        case 3:
            while True:
                print("3. Buscar producto: Busque segun el producto o su posicion en al lista.")
                _selector=input(f"Por favor, elija el ingreso: nombre del producto (1), su posicion (2) o solo enter para salir: (1/2/): ").strip()
                while _selector!="" and not _selector.isdigit():
                    print("Error de tipeo, solo numeros o espacio en blanco para continuar o salir ")
                    _selector=input(f"Por favor, elija el ingreso: nombre del producto (1), su posicion (2) o nada para salir: (1/2/)").strip()
                if _selector=="":
                    print(f"Finalizando busqueda de productos.\n....\n...\n..\n.")
                    break
                else: 
                    opcion_int= int(_selector) # Solo cuando se valida que se ingreso un numero permite continuar con la carga         
                if opcion_int==1:
                    busquedaNombre= input("Ingrese nombre de producto: ").strip().title()
                    if (busquedaNombre.isdigit()) or (not busquedaNombre.isalpha()) or busquedaNombre=="":
                        print("Error de tipeo, vuelva a intentarlo")    
                        continue                    
                    centinela=False # Centinela de cambio de estado. Permite imprimir una situacion unica
                    for n in range(len(tupla_productoLista)):
                        if tupla_productoLista[n][0]==busquedaNombre: # Como es una lista de listas, se busca el indice y su posicion (dato) que coincida con el nombre a buscar (dato)
                            print(f"{busquedaNombre} se encuentra en la posicion {n}.\n Tipo: {tupla_productoLista[n][1]}.\n Precio: {tupla_productoLista[n][2]}.") # Se imprime cada posicion en la sublista
                            centinela=True # Se cambia de estado el centinela 
                            break
                        else:
                            print("Buscando\n...\n..\n.")
                    if centinela==False: 
                        print(f"El producto {busquedaNombre} no se encuentra en la lista.")                                                                                                         
                elif opcion_int==2:
                    busquedaPosicion= input("Ingrese posicion de producto: ") 
                    if (not busquedaPosicion.isdigit()) or busquedaNombre=="":
                        print("Error de tipeo, vuelva a intentarlo")    
                        continue 
                    busquedaNumPosicion= int(busquedaPosicion) # Se castea a entero para validar el rango ingresado
                    if busquedaNumPosicion>len(tupla_productoLista) or busquedaNumPosicion<len(tupla_productoLista): # Se corrobora que el numero ingresado no sea inferior o superior a la longitud de indices de la tupla
                        print("La posicion no coincide a la lista, vuelva a intentarlo.")
                        continue
                    for n in range (len(tupla_productoLista)):
                        if n==busquedaNumPosicion: # Se busca solo el indice que coincida con el ingresado. 
                            print(f"La posicion {n} contine {tupla_productoLista[n][0]}.\nTipo: {tupla_productoLista[n][1]}.\n Precio: {tupla_productoLista[n][2]}.")
                            break
                        else:
                            print("Buscando\n...\n..\n.")                    
                else:
                    print(f"La opciones elegida fue {opcion_int}, solo puede ser 1 o 2, vuelva a intenarlo")                     
        case 4:       
            while True:
                print("4. Eliminar producto: Elimine segun el producto o su posicion en al lista.")
                _selector=input(f"Por favor, elija el ingreso: nombre del producto (1), su posicion (2) o solo enter para salir: (1/2/): ").strip()
                while _selector!="" and not _selector.isdigit():
                    print("Error de tipeo, solo numeros o espacio en blanco para continuar o salir ")
                    _selector=input(f"Por favor, elija el ingreso: nombre del producto (1), su posicion (2) o nada para salir: (1/2/)").strip()
                if _selector=="":
                    print(f"Finalizando elimnacion de productos.\n....\n...\n..\n.")
                    break
                else: 
                    opcion_int= int(_selector) # Solo cuando se valida que se ingreso un numero permite continuar con la carga  
                print(f"La lista actual es: {productoLista}. ")
                if opcion_int==1:
                    centinela=False
                    eliminarNombre= input("Ingrese nombre de producto: ").strip().title()
                    if (eliminarNombre.isdigit()) or (not eliminarNombre.isalpha()) or eliminarNombre=="":
                        print("Error de tipeo, vuelva a intentarlo")    
                        continue 
                    for n in range(len(productoLista)):
                        if productoLista[n][0]==eliminarNombre: #Simil busqueda de productos, busca por indice y elemento
                            productoEliminado= productoLista.pop(n) # Es mejor .pop() que remove ya que solo necesita el indice, en cambio requiere el dato. ej: .remove(productoLista[n])
                            print(f"Se elimino {productoEliminado}. La lista actual es {productoLista}")
                            centinela=True # Se cambia de estado el centinela 
                            break
                        else:
                            print("Buscando\n...\n..\n.")
                    if centinela==False:
                        print(f"El producto {eliminarNombre} no se encuentra en la lista.")
                if opcion_int==2:                   
                    eliminarIndice= input("Ingrese la posicion del producto: ").strip().title()
                    if (not eliminarIndice.isdigit()) or eliminarIndice=="":
                        print("Error de tipeo, vuelva a intentarlo")    
                        continue 
                    eliminarNumIndice= int(eliminarIndice)
                    if eliminarNumIndice>len(productoLista) or eliminarNumIndice<len(productoLista):
                        print("La posicion no coincide a la lista, vuelva a intentarlo.")
                        continue
                    centinela=False
                    for n in range(len(productoLista)):
                        if n==eliminarNumIndice:
                            productoEliminado= productoLista.pop(n)                         
                            print(f"Se elimino {productoEliminado}. La lista actual es {productoLista}")
                            centinela=True
                            break
                        else:
                            print("Buscando\n...\n..\n.")
                    if centinela==False:
                        print(f"El producto {eliminarNumIndice} no se encuentra en la lista.")
        case 5: 
            print("5. Salir: ")
            print("\nFinalizando el sistema de gestión de productos.")
            print("¡Gracias por volver. Hasta la proxima!")
            print("Cerrando programa\n...\n..\n.")
            break





