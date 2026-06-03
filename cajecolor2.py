import json
import os
import time
from datetime import datetime
from rich import print
from rich.panel import Panel
from rich.align import Align
from rich.console import Console 
from rich.prompt import FloatPrompt
from rich.prompt import Prompt
console = Console(force_terminal=True)

numero_cuenta = ()
os.system('cls') 

class CajeroAutomatico:
    def __init__(self):
            self.console = Console(force_terminal=True)
            self.archivo_cuentas = "cuentas.json"
            self.panel_bienvenida = Panel(
                Align.center(" Cajero Automático [bold green]by Chiqui Reyes[/bold green]!"), 
                title="Bienvenida", 
                subtitle="Versión 2026", 
                style="cyan", 
                expand=True
                )

     #  limpiar la pantalla
    def limpiar_pantalla(self):
        os.system('cls' if os.name == 'nt' else 'clear')        
    # Cargar datos
    def cargar_datos(self):
        if not os.path.exists(self.archivo_cuentas):
            return {}
        with open(self.archivo_cuentas, 'r') as archivo:
            return json.load(archivo)

    #  guardar datos
    def guardar_datos(self, datos):
        with open(self.archivo_cuentas, 'w') as archivo:
            json.dump(datos, archivo, indent=4)

    # Registro de datos
    def registrar_usuario(self):
        contenido = "    <<<--- Registro --->>>    "
        panel_4 = Panel(Align.center(contenido), style="cyan", expand = False)
        self.console.print(panel_4)
        cuentas = self.cargar_datos()
        numero_cuenta = input("Ingrese un número de cuenta (4 dígitos): ")
        
        # Validación del número de cuenta
        if len(numero_cuenta) != 4 or not numero_cuenta.isdigit():
            numero_error = "Error: El número de cuenta debe tener exactamente 4 números."
            panel_error = Panel(Align.center(numero_error), style="red", expand=False)
            self.console.print(panel_error)
            return
        
        if numero_cuenta in cuentas:
            cuenta_error = f"Error: La cuenta [bold red]{numero_cuenta}[/bold red] ya está registrada."
            panel_error = Panel(Align.center(cuenta_error), style="red", expand=False)
            self.console.print(panel_error)
            return
            
        pin = input("Ingrese un PIN (4 dígitos): ")
        
        # Validación del PIN
        if len(pin) != 4 or not pin.isdigit():
            pin_error = "Error: El PIN debe tener exactamente 4 números."
            panel_error = Panel(Align.center(pin_error), style="red", expand=False)
            self.console.print(panel_error)
            return
            
        cuentas[numero_cuenta] = {
            "pin": pin,
            "saldo": 0.0,
            "historial": []
        }
        self.guardar_datos(cuentas)
        exito_panel = Panel(Align.center("¡Cuenta registrada con éxito!"), style="green", expand=False)
        self.console.print(exito_panel)

    # registro de transacciones
    def registrar_transaccion(self, numero_cuenta, tipo, monto):
        cuentas = self.cargar_datos()
        fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        transaccion = {
            "fecha": fecha,
            "tipo": tipo,
            "monto": monto
        }
        cuentas[numero_cuenta]["historial"].append(transaccion)
        self.guardar_datos(cuentas)
        

    # consulta de saldo
    def consultar_saldo(self, numero_cuenta):
        cuentas = self.cargar_datos()
        saldo = cuentas[numero_cuenta]["saldo"]
        texto_saldo = f"\nSu saldo actual es: [bold yellow]${saldo:.2f}[/bold yellow]"
        panel_saldo = Panel(Align.center(texto_saldo), title="Saldo Actual", style="green", expand=True)    
        self.console.print(panel_saldo)

    # deposito de dinero
    def depositar(self, numero_cuenta):
        pregunta_panel = Panel("[bold cyan]    <<<---- Cantidad a depositar ---->>>> [/bold cyan]", style="cyan", expand=False)
        self.console.print(pregunta_panel)
        monto = FloatPrompt.ask("[bold magenta]>[/bold magenta] Ingrese el monto a depositar")
        self.console.print(Align.center(f"\n[green]✓ Monto registrado:[/green] [yellow]${monto:,.2f}[/yellow]"))
        
        if monto > 0:
            cuentas = self.cargar_datos()
            cuentas[numero_cuenta]["saldo"] += monto
            self.guardar_datos(cuentas)
            self.registrar_transaccion(numero_cuenta, "Depósito", monto)
            texto_deposito = f"¡Depósito exitoso! Ha depositado [bold green]${monto:.2f}[/bold green]"
            panel_deposito = Panel(Align.center(texto_deposito), title="Depósito Realizado", style="green", expand=True)  
            self.console.print(panel_deposito)
        else:
            texto_error = "Monto inválido. Debe ser mayor a $0."
            panel_error = Panel(Align.center(texto_error), title="Error de Depósito", style="red", expand=True) 
            self.console.print(panel_error)

    # retiro de dinero
    def retirar(self, numero_cuenta):
        monto = float(input("\nIngrese la cantidad a retirar: $"))
        if monto > 0:
            cuentas = self.cargar_datos()
            if cuentas[numero_cuenta]["saldo"] >= monto:
                cuentas[numero_cuenta]["saldo"] -= monto
                self.guardar_datos(cuentas)
                self.registrar_transaccion(numero_cuenta, "Retiro", -monto)
                exito_panel = Panel(Align.center(f"¡Retiro exitoso! Ha retirado ${monto:.2f}"), style="green", expand=True)
                console.print(exito_panel)
            else:
                error_panel = Panel(Align.center("Fondos insuficientes para realizar esta operación."), style="red", expand=True)
                self.console.print(error_panel)
        else:
            error_panel = Panel(Align.center("Monto inválido. Debe ser mayor a $0."), style="red", expand=True)
            self.console.print(error_panel)

    #    historial de transacciones
    def ver_historial(self, numero_cuenta):
        cuentas = self.cargar_datos()
        historial = cuentas[numero_cuenta]["historial"]
        texto_historial = "    <<<--- Historial de Transacciones --->>>    "
        panel_histo = Panel(texto_historial, style="cyan", expand=False)
        self.console.print(panel_histo)
        if not historial:
            transaciones_panel = Panel(Align.center("No hay transacciones registradas en esta cuenta."), style="yellow", expand=False)
            self.console.print(transaciones_panel)
        else:
            for t in historial:
                self.console.print(f"[{t['fecha']}] {t['tipo']}: ${abs(t['monto']):.2f}")

    # menú principal
    def menu_principal(self, numero_cuenta):
        self.limpiar_pantalla()  
        texto_menu = Panel (    
            "[bold green]Cajero Automático by Chiqui Reyes![/bold green]\n\n"
            "=== MENÚ CAJERO AUTOMÁTICO ===\n\n"
            "1. Consultar saldo\n"
            "2. Depositar dinero\n"
            "3. Retirar dinero\n"
            "4. Ver historial de transacciones\n"
            "5. Salir\n\n"
        )
            
        # Bucle del menú principal con usuario ingresado
        while True:
            self.console.print(self.panel_bienvenida)
            panel_3 = Panel(Align.center(texto_menu), title="Bienvenida", subtitle="Versión 2026", style="cyan", expand=False, border_style="blue")
            self.console.print(Align.center(panel_3))
            opcion_1 = input("\nSeleccione una opción (1-5)")
            
            if opcion_1 == '1':
                self.limpiar_pantalla()
                self.console.print(self.panel_bienvenida)
                self.consultar_saldo(numero_cuenta)  
                input("Presione Enter para continuar...")        
                self.limpiar_pantalla()       
                                
            elif opcion_1 == '2':
                self.limpiar_pantalla()
                self.console.print(self.panel_bienvenida)  
                self.depositar(numero_cuenta)  
                input("Presione Enter para continuar...")
                self.limpiar_pantalla()
                
            elif opcion_1 == '3':
                self.limpiar_pantalla()
                self.console.print(self.panel_bienvenida)
                self.retirar(numero_cuenta)
                self.consultar_saldo(numero_cuenta) 
                input("Presione Enter para continuar...")
                self.limpiar_pantalla()
                
            elif opcion_1 == '4':
                self.limpiar_pantalla()
                self.console.print(self.panel_bienvenida)
                self.ver_historial(numero_cuenta)
                input("Presione Enter para continuar...")
                self.limpiar_pantalla()
                
            elif opcion_1 == '5':
                self.console.print("\n[bold yellow]Saliendo del menú principal... ¡Hasta luego![/bold yellow]\n")
                break  
            else:
                self.console.print("\n[bold red]Opción inválida. Por favor, seleccione del 1 al 5.[/bold red]\n")
                input("Presione Enter para intentar de nuevo...")
                self.limpiar_pantalla()

   

    # inicio del programa        
    def iniciar_sesion(self):
        
        texto_cabecera = ("    <<<--- FORMULARIO DE ACCESO --->>>    ")
        self.console.print(Panel((texto_cabecera), style="cyan", expand=False))
        cuentas = self.cargar_datos() 
        self.console.print(Panel("[bold white] 👤 CUENTA [/bold white]", style="blue", expand=False))
        numero_cuenta = Prompt.ask("[cyan]  ↳ Ingrese el número[/cyan]")
        self.console.print(Panel("[bold white] 🔒 CONTRASEÑA [/bold white]", style="blue", expand=False))
        pin = Prompt.ask("[cyan]  ↳ Ingrese su PIN[/cyan]", password=True)
        
        if numero_cuenta in cuentas and cuentas[numero_cuenta]["pin"] == pin:
            self.console.print(Panel("[bold green]¡Inicio de sesión exitoso![/bold green]", style="green", expand=False))
            time.sleep(1)
            return numero_cuenta
        else:
            self.console.print(Panel("[bold red]Número de cuenta o PIN incorrectos.[/bold red]", style="red", expand=False))
            time.sleep(2)   
            self.limpiar_pantalla()
            self.inicio_usuario()
            return None

    # inicio del programa con menú de opciones
    def inicio_usuario(self):
        self.console.print(self.panel_bienvenida)
        contenido = Panel(f"Cajero Automático  [bold green]by Chiqui Reyes[/bold green]!\n\n\n"
                    f"[yellow]1.[/yellow] Iniciar sesión\n\n"
                    f"[yellow]2.[/yellow] Registrar cuenta nueva\n\n"
                    f"[yellow]3.[/yellow] [bold red]Salir[/bold red]\n\n")

        panel_2 = Panel(
            contenido, 
            title="Bienvenida", 
            subtitle="Versión 2026", 
            style="cyan", 
            expand=False, 
            border_style="blue"
        ) 
        self.console.print(Align.center(panel_2))
        
        opcion = input("\nSeleccione una opción (1-3): ")
        # lógica de opciones del menú de inicio
        if opcion == "1":
            self.limpiar_pantalla()
            self.console.print(self.panel_bienvenida)
            cuenta_activa = self.iniciar_sesion()
            if cuenta_activa:
                self.menu_principal(cuenta_activa)

        elif opcion == "2":
            print("\n[Simulación] Abriendo registro de cuenta nueva...  2  ")
            self.limpiar_pantalla()
            self.console.print(self.panel_bienvenida)
            self.registrar_usuario()
            input("Presione Enter para continuar...")
            self.limpiar_pantalla()
            self.inicio_usuario()
            
        elif opcion == "3":
            print("\n[Salida] Saliendo del programa. ¡Adiós!  3  ")

        else:
            self.console.print(Panel("[bold red]Opción inválida.[/bold red]", style="red", expand=False))
            time.sleep(2)
            self.limpiar_pantalla()
            self.inicio_usuario()


    # === INICIO DEL PROGRAMA ===
if __name__ == "__main__":
    # 1. Instanciamos la clase (creamos el objeto cajero)
    cajero = CajeroAutomatico()
    # 2. Encendemos el cajero llamando a su método de inicio
    cajero.inicio_usuario()
    
    