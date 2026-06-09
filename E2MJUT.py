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
# creando una clase llamada "Estudiante"
class Estudiante():
    def __init__ (self, nombre, nota):
        # Se crea un atributo llamado 'nombre'
        self.nombre = nombre
        # Se crea un atributo llamado 'nota'
        self.nota = nota

    def imprimir(self):
        print(f"Nombre: {self.nombre} \nNota: {self.nota}")

    def resultados(self):
        if self.nota >= 60:
            print("¡Has APROBADO!")
        else:
            print("¡Has REPROBADO!")

#Crear primer objeto Estudiante
estudiante1 = Estudiante("maria Jose",60)
estudiante1.imprimir()
estudiante1.resultados()

