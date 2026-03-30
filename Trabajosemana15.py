#Crear el listado de estdudiantes de TIC
listado_estudiantes = []
def nuevo_estudiante(nombre, apellido, edad, genero):
    estudiante = {
        "id": len(listado_estudiantes) + 1 ,
        "nombre": nombre,
        "apellido": apellido,
        "edad": edad,
        "genero": genero
    }
    listado_estudiantes.append(estudiante)
print("Estudiante agregado exitosamente")
def funcion_listado_estudiantes():
    print("------------Lista de estudantes------------")
    for estudiante in listado_estudiantes:
        print(f"ID: {estudiante["id"]}\n"
              f"Nombre: {estudiante ["nombre"]}\n"
              f"Apellido: {estudiante["apellido"]}\n"
              f"Edad: {estudiante["edad"]}\n"
              f"Género: {estudiante["genero"]}\n")       
    print("*"*40)
def actualizar_estudiante():
    print("------------Actualizar estudiante------------")
    funcion_listado_estudiantes()
    id = int(input("Ingrese el ID del estudiante a actualizar: "))
    for estudiante in listado_estudiantes:
        if estudiante["id"] == id:
            nombre = input("Ingrese el nuevo nombre del estudiante: ")
            apellido = input("Ingrese el nuevo apellido del estudiante: ")
            edad = input("Ingrese la nueva edad del estudiante: ")
            genero = input("Ingrese el nuevo género del estudiante Masculino o Femenino  NOTA: no existen más géneros: ")
            estudiante["nombre"] = nombre
            estudiante["apellido"] = apellido
            estudiante["edad"] = edad
            estudiante["genero"] = genero
            print("Estudiante actualizado exitosamente")
            break
print("No se encontró el estudiante con el ID proporcionado")
def eliminar_estudiante():
    print("------------Eliminar estudiante------------")
    funcion_listado_estudiantes()
    id = int(input("Ingrese el ID del estudiante a eliminar: "))
    for estudiante in listado_estudiantes:
        if estudiante["id"] == id:
            listado_estudiantes.remove(estudiante)
            print("Estudiante eliminado exitosamente")
            break   
while True:
        print("Bienvenido al sistema de gestión de estudiantes de TIC")
        print("------------MENU DE OPCIONES------------")
        print("1. Lista de estudiantes")
        print("2. Nuevo estudiante")
        print("3. Actualizar estudiante")
        print("4. Eliminar estudiante")
        print("5. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1" or opcion == "1." or opcion == "Lista de estudiantes":
            funcion_listado_estudiantes()
        elif opcion == "2" or opcion == "2." or opcion == "Nuevo estudiante":
            nombre = input("Ingrese el nombre del estudiante: ")
            apellido = input("Ingrese el apellido del estudiante: ")
            edad = input("Ingrese la edad del estudiante: ")
            genero = input("Ingrese el género del estudiante: ")
            nuevo_estudiante(nombre, apellido, edad, genero)
        elif opcion == "3":
            actualizar_estudiante( )
        elif opcion == "4":
            eliminar_estudiante()
        elif opcion == "5":
            print("Gracias por usar el sistema de gestión de estudiantes de TIC. ¡Hasta luego!")
            break
        
        