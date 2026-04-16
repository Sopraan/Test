herramientas=[]
existencias=[]

menu= 0

while menu != 8:
    print("------------------------------")
    print("1. Cargar Herramientas")
    print("2. Cargar Existencias")
    print("3. Ver Inventario")
    print("4. Consultar Stock")
    print("5. Ver Agotados")
    print("6. Agregar Producto")
    print("7. Actualizar Stock")
    print("8. Salir")
    print("------------------------------")

#validacion para navegar por menu
    menu = input("Seleccion de opciones: ")
    while not menu.isdigit() or not (1 <= int(menu)<=8):
        print("Error, Ingresa un numero del 1 al 8 ")
        menu = input("Seleccion de opciones: ")
    menu= int(menu)    

#chequeo de existencia de la herramienta y validacion de vacio

    if menu == 1:
        cantidad_de_herramientas=input("Ingresa la cantidad de herramientas a vender: ")
        while not cantidad_de_herramientas.isdigit() or int(cantidad_de_herramientas) <= 0:
            print("Error,un numero o una cantidad mayor a 0")
            cantidad_de_herramientas=input("Ingresa la cantidad de herramientas a vender: ")
        cantidad_de_herramientas=int(cantidad_de_herramientas)

        for i in range(cantidad_de_herramientas):
            herramientas_a_cargar= input(f"Ingresa el nombre de la {i+1}. herramienta a vender: ")
            herramientas_minuscula=[i.lower() for i in herramientas]

            while herramientas_a_cargar == "" or herramientas_a_cargar.lower() in herramientas_minuscula:
                if herramientas_a_cargar == "":
                    print("Error, nombre vacio ")
                elif herramientas_a_cargar.lower() in herramientas_minuscula:
                    print("Error, ya se encuentra la herramienta")

                herramientas_a_cargar= input(f"Ingresa el nombre de la {i+1}. herramienta a vender: ")
            herramientas.append(herramientas_a_cargar)




    # Ingreso de existencias y sincronización herramientas
    elif menu == 2:
        if len(herramientas) == 0:
            print("Error, primero tenes que cargar las herramientas")
        else:
            existencias=[]

            for i in range(len(herramientas)):
                unidades_en_venta=input(f"Herramienta: {herramientas[i]}  cantidad: ")
                while not unidades_en_venta.isdigit() or int(unidades_en_venta) < 0:
                    print("Error, ingresar la cantidad en numero y mayor a 0 ")
                    unidades_en_venta=input(f"Herramienta: {herramientas[i]}  cantidad: ")
                existencias.append(int(unidades_en_venta))


#chequea existencias y demuesta en ciclo el stock de cada herramienta
    elif menu == 3:
        if len(herramientas) == 0:
            print("No hay herramientas cargadas")
        else:
            for i in range(len(herramientas)):
                print(f"Herramienta: {herramientas[i]} - Stock: {existencias[i]}")



#consulta de stock por nombre de herramienta
    elif menu == 4:
        if len(herramientas) == 0:
            print("No hay herramientas cargadas")
        else:

            consulta_herramienta= input("Ingresa el nombre de la herramienta para saber su stock: ")
            while not consulta_herramienta.isalpha():
                print("Error, no se pueden ingresar numeros")
                consulta_herramienta= input("Ingresa el nombre de la herramienta para saber su stock: ")

            for i in range(len(herramientas)):
                if herramientas[i].lower() == consulta_herramienta.lower():
                    print(f"{herramientas[i]} - Stock: {existencias[i]}")
                    break
            else:
                print("Error, la herramienta no existe en el registro")



# chequeo de stok en cero , despues print de los que queos en cero   
    elif menu == 5:

        if len(herramientas) == 0:
            print("No hay herramientas cargadas")
        else:
            for i in range(len(herramientas)):
                if existencias[i] == 0:
                    break
            else:
                print("No hay Herramientas agotadas")
            for i in range(len(herramientas)):
                if existencias[i] == 0:
                    print(f"Herramienta: {herramientas[i]} - Stock: {existencias[i]}") 
           


#validacion de la existencia de la herramienta, se pide el stock para la nueva herramienta y se agrega a la lista de herramienta y a la de existencias, mediante indice

    elif menu == 6:

        if len(herramientas) == 0:
            print("Error, primero tener que tener herramientas cargadas para poder agregar a las existencias")
       
        else:
            nueva_herramienta=input("Ingresa el nombre de la nueva herramienta a vender: ")
            herramientas_minuscula=[i.lower() for i in herramientas]

            if nueva_herramienta == "":
                print("Error, nombre vacio, ingresar nombre ")
            
            elif nueva_herramienta.lower() in herramientas_minuscula:
                print("Error, la herramienta ya existe en el sistema")
            
            else:
                stock_nuevo_producto=input("Ingresa el stock el nuevo producto")
                
                while not stock_nuevo_producto.isdigit() or int(stock_nuevo_producto) < 0:
                    print("Error, ingresa un numero mayor o igual a 0")
                    stock_nuevo_producto=input("Ingresa el stock el nuevo producto")
                
                stock_nuevo_producto=int(stock_nuevo_producto)    
                herramientas.append(nueva_herramienta)
                existencias.append(stock_nuevo_producto)   





    elif menu == 7:

        if len(herramientas) == 0:
            print("No hay herramientas cargadas")
        else:
            item=input("Ingresa el nombre de la herramienta")
            for i in range(len(herramientas)):
                if herramientas[i].lower() == item.lower():

                    print("1. Venta: ")
                    print("2. Ingreso:")

                    mini_menu= input("Ingesa una opcion: ")
                
                    while not mini_menu.isdigit() or not (1<= int(mini_menu) <= 2):
                        print("Error, ingresa 1 o 2")
                        mini_menu= input("Ingesa una opcion: ")
                    mini_menu=int(mini_menu)

                    cantidad= input("Ingresa la cantidad deseada")

                    while not cantidad.isdigit() or int(cantidad) < 0:
                        print("Error, ingresa un numero mayor a 0")
                        cantidad= input("Ingresa la cantidad deseada")
                    cantidad= int(cantidad)

                    if mini_menu == 1:
                        if cantidad > existencias[i]:
                            print("Error, no hay stock suficiente")
                        else:
                            existencias[i]= existencias[i] - cantidad
                            print("Venta realizada")    

                    elif mini_menu == 2:
                        existencias[i]= existencias[i] + cantidad
                        print("Stock actualizado")

                    break
            else:
                print("Error, la herramienta no existe")


