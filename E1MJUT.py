# MJUT
import pyfiglet
from colorama import init, Fore, Back, Style


init()
titulo = pyfiglet.figlet_format("MariaJose")

print(Fore.CYAN + titulo + Style.RESET_ALL)

print(Fore.MAGENTA+ "Texto en color rojo")
from rich.console import Console

console = Console()

console.print("👤 [bold cyan]Nombre:[/bold cyan] MARIA JOSE")
console.print("🎂 [green]Edad:[/green] 18")
console.print("✅ [bold]Proceso completado[/bold]")

# funcion para conectar tres proyectos en una sola cadena
def concatenar_proyecto (p1, p2, p3):
    resultado =p1 + " | " + p2 + " | " + p3 # separa con |
    return resultado # devuelve la cadena combinada
# solicitamos los nombres de tres proyectos
proyecto1 = input(" 📽️nombre del proyecto 1:")
proyecto2 = input(" ‍🌾nombre del proyecto 2:")
proyecto3 = input(" 👨‍🏫nombre del proyecto 3:")
# crear una clase alumnos con nombre y promedio en python

# se define la clase llmada alumno
class Alumno:
    # Método constructor que se ejecuta automáticamente al crear un nuevo objeto
    def __init__ (self, nombre, promedio):
        # Se crea un atributo llamado 'nombre' y se le asigna el valor recibido por parámetro
        self.nombre = nombre
        # Se crea un atributo llamado 'promed6' s le asigna el valor recibido por parametro
        self.promedio = promedio

    # Método para obtener el nombre del alumno (getter)
    def obtener_nombre(self):
        return self.nombre  # Devuelve el nombre almacenado en el atributo

    # Método para obtener el promedio del alumno (getter)
    def obtener_promedio(self):
        return self.promedio # Devuelve el promedio almacenado

    # Método para modificar el promedio del alumno (setter)
    def cambiar_promedio(self, nuevo_promedio):

        self.promedio = nuevo_promedio # Se actualiza el valor del atributo 'promedio'
# Se solicita al usuario que ingrese el promedio del alumno, convirtiendolo a float
nombre_ingresado = input("Ingrese el nombre del alumno: ")

promedio_ingresado = float(input("Ingrese el promedio del alumno: "))

# Se crea un objeto de la clase Alumno con los datos ingresados por el usuario
alumno1 = Alumno(nombre_ingresado, promedio_ingresado)

# Se muestra el nombre del alumno usando el método obtener_nombre()
print("Nombre del alumno:", alumno1.obtener_nombre())

# Se muestra el promedio del alumno usando el método obtener_promedio()
print("Promedio del alumno:", alumno1.obtener_promedio())

# Se solicita un nuevo promedio al usuario para modificar el dato existente
nuevo_promedio = float(input("Ingrese un nuevo promedio para el alumno: "))

# Se llama al método cambiar promedio para actualizar el promedio del alumno
alumno1.cambiar_promedio(nuevo_promedio)

# Se muestra el nuevo promedio actualizado
print("Nuevo promedio actualizado:", alumno1.obtener_promedio())