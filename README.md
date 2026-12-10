# La caja fuerte de los anillos

**Reporte del proyecto final**

**Autor:** Gabriel Esteban Coba Perdomo

**Colaboración:** la lógica matemática de la solución se desarrolló con la colaboración de Claude, asistente de IA de Anthropic.

## 1. El problema

Una caja fuerte tiene varios anillos en círculo, cada uno con un dígito del 0 al 9. El reto es llevarla de un código inicial a un código de apertura, sabiendo que girar un anillo también mueve a sus dos vecinos.

## 2. Condiciones

- Al girar un anillo una vez, ese anillo suma **1**, su vecino derecho suma **2** y su vecino izquierdo suma **6**.
- Todo es módulo 10: después del 9 viene el 0.
- Los anillos están en círculo: el vecino derecho del último es el primero.
- Se necesitan al menos 3 anillos.

## 3. Lógica matemática

Sea `t[j]` el número de veces que se gira el anillo `j` y `falta[j] = (apertura[j] - inicial[j]) mod 10`. Cada anillo recibe sus propios giros, el doble de los de su vecino izquierdo y seis veces los de su vecino derecho:

```
falta[j] ≡ t[j] + 2·t[j-1] + 6·t[j+1]   (mod 10)
```

Como 10 = 2 × 5, el Teorema chino del resto permite resolver por separado:

- **Módulo 2:** el 2 y el 6 son pares y desaparecen, así que `t[j]` tiene la misma paridad que `falta[j]`.
- **Módulo 5:** como 6 ≡ 1, queda `t[j+1] ≡ falta[j] - t[j] - 2·t[j-1]`. Dos valores seguidos determinan todos los demás, así que se prueban los 25 arranques posibles y sirve el que cierra el círculo.

Cada pareja (paridad, resto módulo 5) corresponde a un único dígito del 0 al 9: las veces que se gira ese anillo.

## 4. El programa

`caja_fuerte.py` tiene cuatro funciones principales:

| Función | Qué hace |
| --- | --- |
| `girar` | Aplica la regla del acertijo a un anillo |
| `resto_5` | Resuelve la parte módulo 5 probando los 25 arranques |
| `resolver` | Calcula lo que falta, la paridad y el resto, y los combina |
| `verificar` | Repite los giros y comprueba que se llega a la apertura |

Uso:

```
python caja_fuerte.py
```

## 5. Ejemplo

```
Código inicial (ej. 4812714): 4812714
Código de apertura (ej. 0000000): 0000000
Veces que hay que girar cada anillo: [4, 0, 9, 0, 5, 3, 6]
Giros en total: 27
Comprobación: True
```

La lista indica cuántas veces girar cada anillo, de izquierda a derecha. El orden en que se hagan los giros no importa.

## 6. Pruebas y límites

- Con 3, 4 y 5 anillos se comparó con la fuerza bruta en todos los códigos posibles, sin diferencias.
- 3000 casos al azar de 3 a 12 anillos se resolvieron y verificaron.
- Con 24 anillos (o múltiplos de 24) solo 1 de cada 25 códigos tiene solución; en ese caso el programa lo avisa.

## 7. Fuentes

- Barrus y Clark, *Teorema chino del resto* (sección 1.23), LibreTexts Español.
- Python Software Foundation, *El tutorial de Python*, https://docs.python.org/es/3/tutorial/
- Claude, asistente de IA (Anthropic): ayuda con el problema, la matemática y explicacion de ciertos errores y organizacion en cuanto el codigo se refiere
- . https://claude.ai
