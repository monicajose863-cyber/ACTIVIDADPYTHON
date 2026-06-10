carreras: tuple[str, ...] = ("Ingeniería de Software", "Contabilidad", "Derecho")



personas: list[tuple[str, str, int, int]] = [
    # nombre, apellido, edad, carrera
]
 
estudiantes: list[dict[str, str | int]] = [
    # Lista de diccionario con nombre, apellido, edad, carrera
]
for _ in range(5):
    nombre=input("nombre: ")
    apellido=input("apellido: ")
    edad=int(input("edad: "))
    carrera=int(input("carrera(0,1 o 2)"))
    
    personas.append((nombre, apellido,edad,carrera))
    
for persona in personas:
        nombre=persona[0]
        apellido=persona[1]
        edad=persona[2]
        carrera=persona[3]
        
        nombre_carrera=carreras[carrera]
        estudiantes.append({
        "nombre": nombre,
        "apellido": apellido,
        "edad": edad,
        "carrera": nombre_carrera
    })
for estudiante in estudiantes:
    print(
        estudiante["nombre"],
        estudiante["apellido"],
        "tiene",
        estudiante["edad"],
        "años y estudia",
        estudiante["carrera"]  
    )