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
# creando una clase llamada "Calculadora"
class Calculadora():
    def __init__ (self, num1, num2):
        # Se crea un atributo llamado '_num1'
        self._num1 = num1 # Almacena el primer numero
        # Se crea un atributo llamado '_num2'
        self._num2 = num2 # Almacena el segundo numero

    def suma(self):
        resultado = self._num1 + self._num2 # Suma Los dos numeros
        print(f"El resultado de la suna es: {self._num1} + {self._num2} = {resultado}")

    def resta(self):
        resultado =self._num1 - self._num2 # Resta Los dos numeros
        print(f"El resultado de la resta es: {self._num1} - {self._num2} = {resultado}")

    def division(self):
        resultado = self._num1 // self._num2 # Division entera
        print(f"El resultado de la division es: {self._num1} // {self._num2} = {resultado}")

    def multiplicacion(self):
        resultado = self._num1 * self._num2 # Multiplica los dos numeros
        print(f"El resultado de la multiplicacion es: {self._num1} * {self._num2} = {resultado}")

# CREAR OBJETOS Y REALIZAR OPERACIONES
operaciones = Calculadora (15,  5)
operaciones.suma()

operaciones = Calculadora (25,  9)
operaciones.resta()

operaciones = Calculadora (16,  6)
operaciones.division()

operaciones = Calculadora (4,  3)
operaciones.multiplicacion()

