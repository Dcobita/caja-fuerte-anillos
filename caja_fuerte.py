# La caja fuerte de los anillos
# Girar un anillo: él suma 1, su vecino derecho suma 2 y el izquierdo suma 6 (todo módulo 10, en círculo).
# Dado un código inicial y uno de apertura, calcula cuántas veces girar cada anillo.


def girar(codigo, i, veces):
    n = len(codigo)
    der, izq = (i + 1) % n, (i - 1) % n
    codigo[i] = (codigo[i] + veces) % 10
    codigo[der] = (codigo[der] + 2 * veces) % 10
    codigo[izq] = (codigo[izq] + 6 * veces) % 10


def resto_5(falta):
    n = len(falta)
    for a in range(5):
        for b in range(5):
            t = [a, b]
            for i in range(1, n + 1):
                t.append((falta[i % n] - t[i] - 2 * t[i - 1]) % 5)
            if t[n] == a and t[n + 1] == b:
                return t[:n]


def resolver(inicial, apertura):
    falta = [(a - c) % 10 for c, a in zip(inicial, apertura)]
    paridad = [f % 2 for f in falta]
    resto = resto_5(falta)
    if resto is None:
        return None
    tabla = {(g % 2, g % 5): g for g in range(10)}
    return [tabla[p, r] for p, r in zip(paridad, resto)]


def verificar(inicial, apertura, giros):
    codigo = list(inicial)
    for i, veces in enumerate(giros):
        girar(codigo, i, veces)
    return codigo == list(apertura)


# ---------------------------------------------------------------
# Programa: pide los códigos y escribe la solución
# ---------------------------------------------------------------
def leer_codigo(texto):
    """Convierte '4812714' (o '4 8 1 2 7 1 4') en [4, 8, 1, 2, 7, 1, 4]."""
    texto = texto.replace(" ", "").replace(",", "")
    if not texto.isdigit():
        raise ValueError("el código solo puede tener dígitos del 0 al 9")
    return [int(c) for c in texto]


if __name__ == "__main__":
    print("La caja fuerte de los anillos (deja vacío el código inicial para salir)")
    while True:
        try:
            texto = input("\nCódigo inicial (ej. 4812714): ").strip()
            if texto == "":
                break
            inicial = leer_codigo(texto)
            apertura = leer_codigo(input("Código de apertura (ej. 0000000): "))
        except ValueError as error:
            print("Error:", error)
            continue
        if len(inicial) != len(apertura):
            print("Error: los dos códigos deben tener los mismos anillos.")
        elif len(inicial) < 3:
            print("Error: se necesitan al menos 3 anillos (cada giro mueve 3).")
        else:
            giros = resolver(inicial, apertura)
            if giros is None:
                print("Este código de apertura no tiene solución desde ese código inicial.")
            else:
                print("Veces que hay que girar cada anillo:", giros)
                print("Giros en total:", sum(giros))
                print("Comprobación:", verificar(inicial, apertura, giros))
