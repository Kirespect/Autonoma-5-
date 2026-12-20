"""Ejemplo académico de anonimización de datos con información ficticia."""
import csv
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
ENTRADA = BASE / "datos_ejemplo.csv"
SALIDA = BASE / "datos_anonimizados.csv"
K = 2


def intervalo_edad(edad):
    """Agrupa la edad en intervalos de diez años."""
    inicio = int(edad) // 10 * 10
    return f"{inicio}-{inicio + 9}"


def zona_general(ciudad):
    """Generaliza la ciudad a una región más amplia."""
    zonas = {
        "Riobamba": "Sierra",
        "Ambato": "Sierra",
        "Quito": "Sierra",
        "Guayaquil": "Costa",
        "Manta": "Costa",
    }
    return zonas.get(ciudad, "Otra zona")


def anonimizar(filas, k=K):
    """Elimina identificadores directos y suprime grupos menores que k."""
    datos = []
    for fila in filas:
        datos.append({
            "edad_intervalo": intervalo_edad(fila["edad"]),
            "zona": zona_general(fila["ciudad"]),
            "servicio": fila["servicio"],
        })

    conteos = Counter(
        (fila["edad_intervalo"], fila["zona"]) for fila in datos
    )

    return [
        fila for fila in datos
        if conteos[(fila["edad_intervalo"], fila["zona"])] >= k
    ]


def main():
    with ENTRADA.open(encoding="utf-8", newline="") as archivo:
        filas = list(csv.DictReader(archivo))

    resultado = anonimizar(filas)

    with SALIDA.open("w", encoding="utf-8", newline="") as archivo:
        campos = ["edad_intervalo", "zona", "servicio"]
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(resultado)

    print("Registros originales:", len(filas))
    print("Registros anonimizados:", len(resultado))
    print("Registros suprimidos:", len(filas) - len(resultado))
    print("Archivo generado:", SALIDA.name)


if __name__ == "__main__":
    main()
