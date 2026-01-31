"Registro de Alumnos"

def agregar_alumnos():
    Nombre=input("Ingrese el nombre del alumno: ")
    Apellido=input("Ingrese el apellido del alumno: ")
    Fecha_de_nac=input("Ingrese la fecha de nacimiento (dd/mm/aaaa) de alumno: ")
    DNI=input("Ingrese el número de DNI del alumno: ")
    Tutor=input("Ingrese el tutor asignado: ")
    Notas=input("Ingrese las notas del alumno separadas por una coma, en caso de no tener, dejar el espacio vacío: ")
    Faltas=input("Ingrese la cantidad de faltas: ")
    Amonestaciones=input("Ingrese la cantidad de amonestaciones: ")
    linea = f"{Nombre}|{Apellido}|{Fecha_de_nac}|{DNI}|{Tutor}|{Notas}|{Faltas}|{Amonestaciones}\n"

    print("Alumno guardado.")

"Mostrar Alumnos "

def mostrar_alumnos():
    archivo = open("Datos_escuela.txt", "r")
    for linea in archivo:
        if linea != "\n":
            print(linea)

    archivo.close()

"Modificar Alumno"

def modificar_alumno():
    dni = input("Ingrese el DNI del alumno a modificar: ")

    archivo = open("Datos_escuela.txt", "r")

    encontrado = False

    for linea in archivo:
        if linea != "\n":
            if dni in linea:
                print("Alumno encontrado. Datos actuales:")
                print(linea)

                print("Ingrese los nuevos datos:")
                Nombre=input("Nuevo nombre: ")
                Apellido=input("Nuevo apellido: ")
                Fecha_de_nac=input("Nueva fecha de nacimiento: ")
                DNI=input("Nuevo DNI: ")
                Tutor=input("Nuevo tutor: ")
                Notas=input("Nuevas notas: ")
                Faltas=input("Nuevas faltas: ")
                Amonestaciones=input("Nuevas amonestaciones: ")

                nueva = f"{Nombre}|{Apellido}|{Fecha_de_nac}|{DNI}|{Tutor}|{Notas}|{Faltas}|{Amonestaciones}\n"
                print("\nREGISTRO MODIFICADO:")
                print(nueva)

                encontrado = True

    archivo.close()

    if encontrado:
        print("Alumno modificado (simulado).")
    else:
        print("No se encontró el alumno.")

"Agregar Alumnos"

def agregar_nuevos_alumnos():
    Nombre = input("Ingrese el nombre del alumno: ")
    Apellido = input("Ingrese el apellido del alumno: ")
    Fecha_de_nac = input("Ingrese la fecha de nacimiento (dd/mm/aaaa) de alumno: ")
    DNI = input("Ingrese el número de DNI del alumno: ")
    Tutor = input("Ingrese el tutor asignado: ")
    Notas = input("Ingrese las notas del alumno: ")
    Faltas = input("Ingrese la cantidad de faltas: ")
    Amonestaciones = input("Ingrese la cantidad de amonestaciones: ")

    linea = f"{Nombre}|{Apellido}|{Fecha_de_nac}|{DNI}|{Tutor}|{Notas}|{Faltas}|{Amonestaciones}\n"

    archivo = open("Datos_escuela.txt", "a")
    archivo.write(linea)
    archivo.close()

    print("Alumno guardado.")

"Expulsar alumnos"

def expulsar_alumno():
    dni = input("Ingrese el DNI del alumno a expulsar: ")

    archivo = open("Datos_escuela.txt", "r")
    archivo_nuevo = open("temp.txt", "w")

    encontrado = False

    for linea in archivo:
        if linea != "\n":
            if dni in linea:
                encontrado = True
            else:
                archivo_nuevo.write(linea)

    archivo.close()
    archivo_nuevo.close()

    import os
    os.remove("Datos_escuela.txt")
    os.rename("temp.txt", "Datos_escuela.txt")

    if encontrado:
        print("Alumno expulsado.")
    else:
        print("No se encontró el alumno.")


