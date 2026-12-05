import random

#Iniciar juego
inicio= input("Iniciar juego (si/no): ")
iniciojuego=inicio.lower

if iniciojuego=="no": 
    print("Good bye")
else:
    ronda = int(input("Ingrese el numero de rondas(1-10): "))

    if (ronda>=1 and ronda<=10):
        #Seleccionne modalidad
        print("Seleccione la modalidad:")
        print("1. Usuario vs PC")
        print("2. Usuario vs Usuario")
        modalidad= input("Ingrese modalidad (1 o 2): ")

        #Modalidad usuario vs PC
        if modalidad=="1":
            print ("Ha seleccionado Usuario vs PC")
            print (" ")
            #Ingresa nombre de jugador
            jugador= input("Ingrese nombre de jugador: ")
            Puntos_jugador=0
            Puntos_PC=0
            Cant_empate=0
            num_ronda=1
            print (" ")

            for num_ronda in range (1,ronda + 1):
                print("***Ronda", num_ronda,"***")
                
                print ("Seleccione una opcion:")
                print ("PIEDRA")
                print ("PAPEL")
                print ("TIJERA")
                opciones_validas= ["PIEDRA", "PAPEL", "TIJERA"]
                sel_usuario= input ("Ingrese opcion ['PIEDRA', 'PAPEL', 'TIJERA']: ").strip().upper()

                while sel_usuario not in opciones_validas:
                    print("Opcion no valida","seleccione una opción valida")
                    sel_usuario= input ("Ingrese opcion ['PIEDRA', 'PAPEL', 'TIJERA']: ").strip().upper()                
        
                PC= random.choice(opciones_validas)                
                print (" ")
                print (jugador, "ha seleccionado: ", sel_usuario)
                print ("La PC ha seleccionado", PC)
                
                #Reglas de juego
                if sel_usuario==PC:
                    Cant_empate+=1
                    print ("EMPATE")
                    print (" ")

                elif ((sel_usuario=="PIEDRA" and PC=="TIJERA") or (sel_usuario=="PAPEL" and PC=="PIEDRA") or (sel_usuario=="TIJERA"and PC=="PAPEL")):
                    print("El ganador es: ", jugador)
                    Puntos_jugador +=1
                    print(" ")

                else:
                    print("El ganador es PC")
                    Puntos_PC+=1
                    print(" ")


                print("Puntaje actual")
                print(jugador,": " ,Puntos_jugador)
                print("PC: ", Puntos_PC)
                print("EMPATES", Cant_empate)
                print(" ")
                      
            if Puntos_jugador>Puntos_PC:
                print(" ")
                print ("****EL GANADOR ES: ****",jugador)
            elif Puntos_jugador<Puntos_PC:
                print(" ")
                print("****EL GANADOR ES:PC****")
            else:
                print (" ")
                print ("****EMPATE****")
                print (" ")

        elif modalidad=="2":
            print ("Ha seleccionado Usuario vs Usuario")
            print("")
            jugador_1=input("Ingrese nombre de jugador 1: ")
            jugador_2=input("Ingrese nombre de jugador 2: ")
            Puntos_jugador1=0
            Puntos_jugador2=0
            Cant_empate=0
            num_ronda=1

            for num_ronda in range (1,ronda+1):
                print("***RONDA", num_ronda,"***")
                print("Seleccione una opción")
                print("PIEDRA")
                print("PAPEL")
                print("TIJERA")
                opciones_validas=["PIEDRA","PAPEL","TIJERA"]
                sel_jugador1=input (f"{jugador_1}, seleccione una opción: ['PIEDRA','PAPEL','TIJERA']: ").strip().upper()
                while sel_jugador1 not in opciones_validas:
                    print(jugador_1,"Opción no valida, seleccione una opción valida: ")
                    sel_jugador1=input (f"{jugador_1}, seleccione una opción: ['PIEDRA','PAPEL','TIJERA']: ").strip().upper()

                sel_jugador2=input(f"{jugador_2}, seleccione una opción: ['PIEDRA','PAPEL','TIJERA']: ").strip().upper()
                while sel_jugador2 not in opciones_validas:
                    print(jugador_2,"Opción no valida, seleccione una opción valida: ")
                    sel_jugador2=input(f"{jugador_2}, seleccione una opción: ['PIEDRA','PAPEL','TIJERA']: ").strip().upper()

                print("Jugador 1 ha seleccionado: ", sel_jugador1)
                print("Jugador 2 ha seleccionado; ", sel_jugador2)

                #Reglas de juego
                if sel_jugador1==sel_jugador2:
                    Cant_empate+=1
                    print ("EMPATE")
                    print (" ")
                
                elif ((sel_jugador1=="PIEDRA" and sel_jugador2=="TIJERA") or (sel_jugador1=="PAPEL" and sel_jugador2=="PIEDRA") or (sel_jugador1=="TIJERA"and sel_jugador2=="PAPEL")):
                    print("El ganador es: ", jugador_1)
                    Puntos_jugador1 +=1
                    print(" ")
                
                else:
                    print("El ganador es: ", jugador_2)
                    Puntos_jugador2 +=1
                    print(" ")
                
                print("Puntaje actual")
                print(jugador_1,": " ,Puntos_jugador1)
                print(jugador_2,": ",Puntos_jugador2)
                print("EMPATES", Cant_empate)

            if Puntos_jugador1>Puntos_jugador2:
                print("El ganador es: ",jugador_1)

            elif Puntos_jugador1<Puntos_jugador2:
                print("El ganador es: ",jugador_2)

            else:
                print("EMPATE")
                print(" ")

        else:
            print("Opcion no valida, good bye")
    #FIN SECCION 1
    else:
        print ("Opcion no valida, seleccione un numero de rondas dentro del rango, Good bye")