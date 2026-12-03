# La caja fuerte de los anillos

Una caja fuerte tiene varios anillos en círculo, cada uno con un dígito del 0 al 9. El reto es llevarla de un código inicial a un código de apertura.

## Condiciones

- Al girar un anillo una vez, ese anillo suma **1**, su vecino derecho suma **2** y su vecino izquierdo suma **6**.
- Todo es módulo 10: después del 9 viene el 0.
- Los anillos están en círculo: el vecino derecho del último es el primero.
- Se necesitan al menos 3 anillos.

## Qué hace el programa

Recibe el código inicial y el de apertura y dice cuántas veces girar cada anillo (el orden de los giros no importa). Usa el Teorema chino del resto: como 10 = 2 × 5, resuelve el problema módulo 2 y módulo 5 por separado y combina los resultados.

## Uso

```
python caja_fuerte.py
```

Ejemplo:

```
Código inicial (ej. 4812714): 4812714
Código de apertura (ej. 0000000): 0000000
Veces que hay que girar cada anillo: [4, 0, 9, 0, 5, 3, 6]
Giros en total: 27
Comprobación: True
```
