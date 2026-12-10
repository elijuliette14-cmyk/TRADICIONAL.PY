def registrar_mascota():
    """Solicita los datos básicos de una mascota por teclado y los devuelve."""
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))
    return nombre, especie, edad
while True:
    try:
        nombre, especie, edad = registrar_mascota()
        print(f"Se ha registrado la mascota: {nombre}, especie: {especie}, edad: {edad}")
    except ValueError:
        print("Error: La edad debe ser un número entero. Por favor, intente nuevamente.")
        continue

    continuar = input("¿Desea registrar otra mascota? (s/n): ")
    if continuar.lower() != "s":
        break
nombre, especie, edad
def defmostrar_informacion(nombre, especie, edad):
     ...

defmostrar_informacion(nombre, especie, edad)
"""Muestra la información de la mascota registrada."""
print(f"Nombre: {nombre}")
print(f"Especie: {especie}")
print(f"Edad: {edad} años")
def defmain():
     ...

defmain()
"""Función principal del programa."""
nombre, especie, edad = registrar_mascota()
def mostrar_informacion(nombre, especie, edad):
     ...

mostrar_informacion(nombre, especie, edad)
if __name__ == "__main__":
            def main():
                 ...

            main()