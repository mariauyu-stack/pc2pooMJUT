#MJUT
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
# creando una clase llamada "Fabrica"
class Fabrica():
    def __init__ (self, llantas, color, precio):
        # Se crea un atributo llamado '_llantas'
        self._llantas = llantas
        # Se crea un atributo llamado '_color'
        self._color = color
        # Se crea un atributo llamado '_precio'
        self._precio = precio

# creando una clase llamada "Moto(Fabrica)"
class Moto(Fabrica):
    def cantidad(self):
        print("La cantidad de llantas: {}\nEl color es: {}\nEl precio es: {}".format(
            self._llantas, self._color, self._precio))

# creando una clase llamada "Carro(Fabrica)"
class Carro(Fabrica):
    def cantidad(self):
        print("La cantidad de llantas: {}\nEl color es: {}\nEl precio es: {}".format(
            self._llantas, self._color, self._precio))

# Crear objeto tipo Moto
print("OBJETO = moto")
moto = Moto (2, "Gris", "Q.200")
moto.cantidad()

# Crear objeto tipo Carro
print("OBJETO = carro")
carro = Carro(4, "Gris", "Q.200")
carro.cantidad()