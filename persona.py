#1. Crear diccioonario con datos personales
persona = {"nombre": "Lucía",
    "edad": 30, 
    "ciudad": "Mar del Plata",
    "hobbies": ["leer", "surf", "viajar"]}
#2.Imprimir el diccionario
print(persona)
#3.Modificar la edad
persona["edad"] = 32
#4.Añadir un nuevo hobby
persona["hobbies"].append("hacer yoga")
#5.Eliminar la clave ciudad
del persona["ciudad"]
#6.Imprimir el diccionario final
print(persona)