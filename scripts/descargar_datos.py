"""
Descarga la base Fantasia desde PhysioNet.

Los registros ocupan del orden de 1 GB y no se versionan en el repositorio:
este script los obtiene a demanda.

    python scripts/descargar_datos.py

Deja el archivo fantasia-database-1.0.0.zip en la raíz del repositorio, que es
donde el notebook lo espera.
"""

import os
import sys
import urllib.request

URL = "https://physionet.org/static/published-projects/fantasia/fantasia-database-1.0.0.zip"
DESTINO = "fantasia-database-1.0.0.zip"


def progreso(bloques, tam_bloque, total):
    if total <= 0:
        return
    descargado = bloques * tam_bloque
    porcentaje = min(100.0, descargado * 100.0 / total)
    sys.stdout.write(f"\r  {porcentaje:5.1f} %  ({descargado / 1e6:.0f} / {total / 1e6:.0f} MB)")
    sys.stdout.flush()


def main():
    if os.path.exists(DESTINO):
        print(f"{DESTINO} ya existe. No se descarga de nuevo.")
        return

    print("Descargando la base Fantasia desde PhysioNet.")
    print("Puede tardar varios minutos según la conexión.\n")

    try:
        urllib.request.urlretrieve(URL, DESTINO, reporthook=progreso)
    except Exception as error:
        print(f"\n\nNo se pudo descargar el archivo: {error}")
        print("\nAlternativa: descargarlo manualmente desde")
        print("  https://physionet.org/content/fantasia/1.0.0/")
        print(f"y dejarlo en esta carpeta con el nombre {DESTINO}")
        sys.exit(1)

    print(f"\n\nListo. Archivo guardado como {DESTINO}")
    print("Ahora se puede ejecutar el notebook en notebooks/")


if __name__ == "__main__":
    main()
