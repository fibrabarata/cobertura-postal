"""Cruce local de los ficheros de Fibra Barata. Python 3.9 o posterior."""
import csv
import re
from argparse import ArgumentParser
from decimal import Decimal
from pathlib import Path


def leer(fichero):
    with Path(fichero).open(encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f)


def clave(s):
    if not re.fullmatch(r"[0-9]{5}", s.strip()):
        raise ValueError(f"Se esperaban cinco cifras en {s!r}")
    return s.strip()


def cruzar(postales, cobertura):
    municipios, grupos = {}, {}
    for fila in leer(cobertura):
        codigo = clave(fila["codigo_ine"])
        if codigo in municipios:
            raise ValueError(f"Municipio repetido en la tabla de cobertura: {codigo}")
        valor = Decimal(fila["pct_hogares_ftth"])
        if not valor.is_finite() or not 0 <= valor <= 100:
            raise ValueError(f"Porcentaje inválido para {codigo}")
        municipios[codigo] = (fila["municipio"], valor)
    for fila in leer(postales):
        cp = clave(fila["codigo_postal_texto"])
        ids = [clave(i) for i in fila["codigos_ine_texto"].split("|")]
        if cp in grupos or len(set(ids)) != len(ids) or len(ids) != int(fila["n_municipios"]):
            raise ValueError(f"Recuento o duplicado en {cp}")
        if set(ids) - municipios.keys():
            raise ValueError(f"Falta cobertura municipal en {cp}")
        grupos[cp] = ids
    return grupos, municipios


def calcular(grupos, municipios):
    for cp, ids in grupos.items():
        if len(ids) < 2:
            continue
        orden = sorted(ids, key=lambda i: (municipios[i][1], i))
        a, b = orden[0], orden[-1]
        minimo, maximo = municipios[a][1], municipios[b][1]
        yield (cp, len(ids), a, minimo, b, maximo, maximo - minimo, " | ".join(ids))


def exportar(grupos, municipios, destino):
    filas = sorted(calcular(grupos, municipios), key=lambda r: (-r[6], r[0]))
    with Path(destino).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["codigo_postal", "municipios", "ine_min", "min_ftth_pct",
                    "ine_max", "max_ftth_pct", "amplitud_pp", "codigos_ine"])
        w.writerows(filas)
    print(f"{len(grupos)} códigos, {len(municipios)} municipios, {len(filas)} compartidos.")
    print("Códigos con una amplitud de al menos 50 puntos:", sum(r[6] >= 50 for r in filas))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("postales")
    parser.add_argument("cobertura")
    parser.add_argument("--salida", default="amplitudes.csv")
    args = parser.parse_args()
    exportar(*cruzar(args.postales, args.cobertura), args.salida)
