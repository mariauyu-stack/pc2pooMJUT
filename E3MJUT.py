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
# Definicion de la clase "Persona"
class Persona:
    def __init__ (self, n, e):
        # Se crea un atributo llamado 'nombre'
        self.nombre = n # Asigna el nombre recibido
        # Se crea un atributo llamado 'edad'
        self.edad = e # Asigna la edad recibida

    def cumpleaños(self):
        self.edad += 1 # Incrementa la edad en 1

p = Persona(input("Ingrese nombre: "), int(input("Ingrese edad: ")))

# Llama dos veces al metodo cumpleaños para sumar 2 años
p.cumpleaños ()
p. cumpleaños ()

# Muestra el resultado con un mensaje bien formado
print(f"{p.nombre} cumple {p.edad} anos")