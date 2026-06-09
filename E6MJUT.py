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
# creando una clase llamada "Mariano"
class Marino():
    def hablar(self):
        print("Hola soy un animal marino!")

#  creando una clase llamada "Pulpo(Mariano)"
class Pulpo(Marino):
    def hablar(self):
        print("Hola soy un pulpo!")

#  creando una clase llamada "Foca(Mariano)"
class Foca(Marino):
    def hablar(self, mensaje):
        # Se crea un atributo llamado 'mensaje'
        self.mensaje = mensaje
        print(mensaje)

marino = Marino()
marino.hablar()

pulpo = Pulpo()
pulpo.hablar()

foca = Foca()
foca.hablar("Hola soy una foca!")