print("Ejericio 1 - Caja de kiosco")

nombre = input("Ingrese el nombre del cliente: ").strip()


while nombre == "" or not nombre.isalpha():
    print("Error: ingrese un nombre valido")
    nombre = input("Cliente: ").strip()


cantidad_str = input("Ingrese la cantidad de productos: ").strip()


while not cantidad_str.isdigit() or int(cantidad_str) == 0:
    print("Error: ingrese un número entero positivo")
    cantidad_str = input("Ingrese la cantidad de productos: ").strip()

cantidad_int = int(cantidad_str)

total_sin_descuento = 0
total_con_descuento = 0

for i in range(1, cantidad_int + 1):
    precio_str = input(f"Producto {i} - Precio: ").strip()

    while not precio_str.isdigit() or int(precio_str) <= 0:
        print("Error: el precio debe ser un entero positivo")
        precio_str = input(f"Producto {i} - Precio: ").strip()


    precio_int = int(precio_str)


    desc = input("Descuento (S/N): ").strip().lower()


    while desc != "s" and desc != "n":
        print("Error: Ingrese S para sí o N para no")
        desc = input("Descuento (S/N): ").strip().lower()


    total_sin_descuento += precio_int

    if desc == "s":
        precio_final = precio_int * 0.9
    else:
        precio_final = precio_int

    total_con_descuento += precio_final


    print(f"Producto {i} - Precio: ${precio_final}")

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad_int

print()
print(f"Total sin descuento: ${total_sin_descuento:.2f}")
print(f"Total con descuento: ${total_con_descuento:.2f}")
print(f"Ahorro total: ${ahorro:.2f}")
print(f"Promedio: ${promedio:.2f}")

print("Ejercicio 2 - Acceso al campus y menú seguro")

usuario_correcta = "alumno"
clave_correcta = "python123"
intentos = 2

print(f"Intentos 1/3")
usuario = input("Usuario: ")
clave = input ("Clave: ")


while intentos <= 3:
    if usuario_correcta != usuario or clave_correcta != clave:
        print("Credenciales inválidas")
        print(f"Intentos {intentos}/3")
        usuario = input("Usuario: ")
        clave = input ("Clave: ")

        if intentos == 3:
            print("Cuenta Bloqueada")

    elif usuario_correcta == usuario and clave_correcta == clave:
        print("Acceso concedido")
        break

    intentos += 1

estado = "1"
cambiar_clave = "2"
mensaje = "3"
salir = "4"

while True:
    print(" 1) Estado  2) Cambiar Clave  3) Mensaje  4) Salir ")
    opcion = input("Seleccione una opción: ")

    if not opcion.isdigit():
        print("Error ingrese un número válido")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > 4:
        print("Error opción fuera de rango")
        continue

    if opcion == 1:
        print("Inscripto")

    elif opcion == 2:
        while True:
                nueva_clave = input("Ingrese su nueva clave: ")

                if len(nueva_clave) < 6:
                    print("Error mínimo 6 caracteres")
                    continue

                confirmar = input("Confirme su nueva clave: ")

                if nueva_clave == confirmar:
                    clave_correcta = nueva_clave
                    print("Clave actualizada")
                    break
                else:
                    print("Error las claves no coinciden")

    elif opcion == 3:
        print("No intentes construir un muro. Esforzate en colocar cada ladrillo de la manera mas perfecta cada dia y cuando te des cuenta tendras un gran muro")

    else:
        opcion == 4
        break

print("Ejercicio 3 - Agendas de turnos con nombres")

lunes = ["", "", "", ""]
martes = ["", "", ""]

nombre = input("Ingrese su nombre: ").strip()
while not nombre.isalpha():
    print("Error: solo se permiten letras")
    nombre = input("Ingrese su nombre: ").strip()

while True:
    print("MENU")
    print("1. Reservar turno ")
    print("2. Cancelar turno por nombre ")
    print("3. Ver agenda del día ")
    print("4. Ver resumen general ") 
    print("5. Cerrar sistema")
    opcion = input("Seleccione una opción: ").strip()

    if opcion.isdigit():
        opcion = int(opcion)

        if opcion >= 1 and opcion <= 5:

            if opcion == 1:
                dia = input("Ingrese dia del turno 1 = Lunes 2 = Martes: ").strip()

                while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
                    print("Error: ingrese 1 o 2")
                    dia = input("Ingrese dia del turno 1 = Lunes 2 = Martes: ").strip()

                dia = int(dia)

                paciente = input("Ingrese nombre del paciente: ").strip()
                while not paciente.isalpha():
                    print("Error: solo se permiten letras")
                    paciente = input("Ingrese nombre del paciente: ").strip()

                if dia == 1:
                    agenda = lunes
                else:
                    agenda = martes

                repetido = 0
                for turno in agenda:
                    if turno == paciente:
                        repetido = 1

                if repetido == 1:
                    print("El paciente ya tiene un turno asignado")
                else:
                    asignado = 0
                    i = 0
                    while i < len(agenda) and asignado == 0:
                        if agenda[i] == "":
                            agenda[i] = paciente
                            if dia == 1:
                                print(f"Turno N°{i+1} dia lunes asignado")
                            else:
                                print(f"Turno N°{i+1} dia martes asignado")
                            asignado = 1
                        i += 1

                    if asignado == 0:
                        print("Turnos ocupados")

            elif opcion == 2:
                nombre_cancelar = input("Ingrese el nombre del paciente que desea cancelar: ").strip()

                while not nombre_cancelar.isalpha():
                    print("Error: solo se permiten letras")
                    nombre_cancelar = input("Ingrese el nombre del paciente que desea cancelar: ").strip()

                encontrado = 0

                for i in range(len(lunes)):
                    if lunes[i] == nombre_cancelar:
                        lunes[i] = ""
                        print("Turno cancelado")
                        encontrado = 1

                for i in range(len(martes)):
                    if martes[i] == nombre_cancelar:
                        martes[i] = ""
                        print("Turno cancelado")
                        encontrado = 1

                if encontrado == 0:
                    print("No se encontró el turno")

            elif opcion == 3:
                dia = input("Ingrese dia del turno 1 = Lunes 2 = Martes: ").strip()

                while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
                    print("Error: ingrese 1 o 2")
                    dia = input("Ingrese dia del turno 1 = Lunes 2 = Martes: ").strip()

                dia = int(dia)

                if dia == 1:
                    print("Agenda Lunes")
                    for i in range(len(lunes)):
                        if lunes[i] == "":
                            print(f"Turno {i+1}: Libre")
                        else:
                            print(f"Turno {i+1}:", lunes[i], "(Ocupado)")
                else:
                    print("Agenda Martes")
                    for i in range(len(martes)):
                        if martes[i] == "":
                            print(f"Turno {i+1}: Libre")
                        else:
                            print(f"Turno {i+1}:", martes[i], "(Ocupado)")

            elif opcion == 4:
                contador_ocupados = 0
                ocupados_lunes = 0
                ocupados_martes = 0

                for turno in lunes:
                    if turno != "":
                        contador_ocupados += 1
                        ocupados_lunes += 1

                for turno in martes:
                    if turno != "":
                        contador_ocupados += 1
                        ocupados_martes += 1

                libres = 7 - contador_ocupados
                print("Libres: ", libres)
                print("Ocupados: ", contador_ocupados)

                if ocupados_lunes > ocupados_martes:
                    print("Lunes tiene más turnos")
                elif ocupados_martes > ocupados_lunes:
                    print("Martes tiene más turnos")
                else:
                    print("Ambos días tienen los mismo turnos")

            elif opcion == 5:
                break

        else:
            print("Error: opción fuera de rango")
    else:
        print("Error: ingrese un número válido")

print("Ejercicio 4 - Escape Room: La bóveda")

energia = 100 
tiempo = 12 
cerraduras_abiertas = 0 
alarma = False 
codigo_parcial = ""
forzar_seguido = 0

nombre = input("Ingrese su nombre agente: ").strip()

while not nombre.isalpha() or nombre == "":
    print("Error: Ingrese un nombre válido: ")
    nombre = input("Ingrese su nombre agente: ").strip()

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    print("Menu de Opciones")
    print("1. Forzar Cerradura - Costo (-20 Energia) (-2 Tiempo)")
    print("2. Hackear Panel - Costo (-10 Energia) (-3 Tiempos)")
    print("3. Descansar - Costo (+15 Energia / MAX 100) (-1 Tiempo)")
    
    opcion = input("Seleccione una opción (1,2,3): ").strip()

    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error: Ingrese un número de los mencionados")
        print("1. Forzar Cerradura - Costo (-20 Energia) (-2 Tiempo)")
        print("2. Hackear Panel - Costo (-10 Energia) (-3 Tiempos)")
        print("3. Descansar - Costo (+15 Energia / MAX 100) (-1 Tiempo)")
        opcion = input("Seleccione una opción (1,2,3): ").strip()
    
    opcion = int(opcion)


    if opcion == 1:
        print("Forzando cerradura (-20 Energia) (-2 Tiempo)")
        energia -= 20
        tiempo -= 2
        forzar_seguido += 1

        if forzar_seguido == 3:
            alarma = True
            print("Se activo la alarma y La cerradura se trabo por forzar demasiadas veces")

        else:

            if energia < 40:
                print("40 de energía posible activación de alarma ")
                numero = input("Seleccione un número para intentar forzar la cerradura sin activar la alarma (1,2,3): ").strip()

                while not numero.isdigit() or int(numero) < 1 or int(numero) > 3:
                    print("Error: Ingrese un número valido")
                    numero = input("Seleccione un número para intentar forzar la cerradura sin activar la alarma (1,2,3): ").strip()

                numero = int(numero)

                if numero == 3:
                    alarma = True
                    print("Alarma encendida")

            if not alarma and cerraduras_abiertas < 3:
                print("Cerradura abierta")
                cerraduras_abiertas += 1

    elif opcion == 2:
        forzar_seguido = 0
        print("Hackeando panel - Costo (-10 Energia) (-3 Tiempos)")
        energia -= 10
        tiempo -= 3

        for i in range(1,5):
            print(f"Hackeo en progreso: {i}/4")
            codigo_parcial += "x"
        
        print(f"Codigo parcial: {codigo_parcial}")

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            print("Cerradura abierta")
            cerraduras_abiertas += 1

    elif opcion == 3:
        forzar_seguido = 0
        print("Descansando - Costo (+15 Energia / MAX 100) (-1 Tiempo)")
        energia += 15
        tiempo -= 1

        if energia > 100:
            print("Energia al maximo")
            energia = 100
            tiempo -= 1
        
        if alarma:
            energia -= 10
            print("La alarma esta encendida y no podes dormir (-10 Energia)")

    if cerraduras_abiertas == 3:
        print("Victoria abriste la bóveda")
        break

    if energia <= 0 or tiempo <= 0:
        print("Derrota te quedaste sin atributos")
        break

    if alarma and tiempo <= 3 and cerraduras_abiertas > 3:
        print("Derrota (Sistema Bloqueado)")
        break

print("Ejercicio 5 - Escape Room: La Arena del Gladiador")

nombre = input("Ingrese su nombre gladiador: ").strip()

while not nombre.isalpha() or nombre == "":
    print("Error: Ingrese un nombre válido: ")
    nombre = input("Ingrese su nombre gladiador: ").strip()

vida_del_gladiador = 100
vida_del_enemigo = 100
pociones = 3
daño_base = 15
daño_base_enemigo = 12
turno_gladiador = True

while vida_del_gladiador > 0 and vida_del_enemigo > 0:
    print(f"Vida de {nombre}: {vida_del_gladiador}")
    print(f"Vida del enemigo: {vida_del_enemigo}")
    print(f"Pociones restantes: {pociones}")
    print("Menu: ")
    print("1. Ataque Pesado")
    print("2. Rafaga veloz")
    print("3. Curar")
    
    opcion = input("Seleccione una opción (1,2,3): ").strip()

    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error: Ingrese un número de los mencionados")
        print(f"Vida de {nombre}: {vida_del_gladiador}")
        print(f"Vida del enemigo: {vida_del_enemigo}")
        print(f"Pociones restantes: {pociones}")
        print("Menu: ")
        print("1. Ataque Pesado")
        print("2. Rafaga veloz")
        print("3. Curar")
        opcion = input("Seleccione una opción (1,2,3): ").strip()
    
    opcion = int(opcion)

    if opcion == 1:

        if vida_del_enemigo < 20:
            daño = daño_base * 1.5
            print(f"Golpe crítico Hiciste {daño} de daño")
            vida_del_enemigo -= daño
        else:
            print("Atacaste al enemigo por 15 puntos de daño")
            vida_del_enemigo -= daño_base

    elif opcion == 2:
        
        for i in range (3):
            vida_del_enemigo -= 5
            print("Golpe conectado por 5 de daño")

    elif opcion == 3:

        if pociones > 0:
            vida_del_gladiador += 30
            pociones -= 1
            if vida_del_gladiador > 100:
                vida_del_gladiador = 100
            print("Pocion aplicada +30 vida")

        else: 
            print("No te quedan pociones")

    if vida_del_enemigo > 0:
        print("Turno del enemigo")
        vida_del_gladiador -= daño_base_enemigo
        print("El enemigo te atacó por 12 puntos de daño")

if vida_del_gladiador > 0:
    print(f"VICTORIA {nombre} a ganado la batalla")

else:
    print(f"DERROTA has caído en combate")