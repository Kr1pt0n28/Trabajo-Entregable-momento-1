# FIT STORE

Aplicación de consola para registrar ventas, consultar cada operación y calcular el total vendido durante la sesión. **Al salir se pierden las ventas** porque el programa las guarda en memoria.

## Requisitos

- Windows con PowerShell. El programa usa el comando `cls` de Windows para limpiar la consola.
- [Git](https://git-scm.com/downloads) para clonar el repositorio.
- [Python 3](https://www.python.org/downloads/windows/). La versión probada es la 3.14.3.

Comprueba que PowerShell reconoce ambos comandos.

```powershell
git --version
python --version
```

## Instalación

Abre PowerShell en la carpeta donde quieras guardar el proyecto. La versión funcional está en la rama `feature/modificaciones`.

```powershell
git clone --branch feature/modificaciones https://github.com/Kr1pt0n28/Trabajo-Entregable-momento-1.git
# Trabajo-Entregable-momento-1
cd Trabajo-Entregable-momento-1
```

Si ya clonaste el repositorio, abre PowerShell en la raíz del proyecto y ejecuta `git switch feature/modificaciones`.

Crea el entorno virtual una sola vez por equipo. Si ya tienes una carpeta `.venv` funcional, puedes omitir este paso.

```powershell
python -m venv .venv
```

El proyecto solo usa la biblioteca estándar de Python. El módulo `os` viene incluido y no hace falta instalar paquetes con `pip`.

## Ejecución

Cada vez que quieras iniciar FIT STORE, abre PowerShell en la carpeta que contiene `main.py` y ejecuta este comando.

```powershell
.\.venv\Scripts\python.exe main.py
```

El comando usa directamente el intérprete del entorno virtual. Puedes ejecutarlo sin activar el entorno.

## Cómo comprobar que funciona

Inicia una sesión nueva y presiona **Enter** cuando el programa te pida volver al menú.

1. Elige **1. Registrar venta**. Escribe `Camiseta` como producto, `25000` como precio unitario y `2` como cantidad.
2. Elige **2. Ver ventas**. Comprueba que la venta aparece con un total de `$ 50000`.
3. Elige **3. Ver total de ventas**. El total de la sesión debe ser `$ 50000`.
4. Elige **4. Salir** para cerrar el programa.

Introduce el precio y la cantidad como números enteros, sin símbolos de moneda, puntos ni comas. Una entrada como `25.000` provoca un error y termina la sesión.

## Dónde modificar el código

El menú y la lógica están en `main.py`. La función `registrar_venta()` calcula el importe y añade la operación a la lista `ventas`. Las funciones `ver_ventas()` y `ver_total()` consultan esa misma lista. Después de modificar el código, repite la prueba anterior.