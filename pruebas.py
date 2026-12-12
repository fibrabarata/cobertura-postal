"""Ejecuta python3 pruebas.py desde este directorio. No requiere acceso a internet."""
import unittest
from decimal import Decimal
from pathlib import Path
from cruce import calcular, clave, leer


class Pruebas(unittest.TestCase):
    def test_ceros(self):
        self.assertEqual(clave(" 01001 "), "01001")
        for invalido in ("1001", "001234", "0000A"):
            with self.assertRaises(ValueError):
                clave(invalido)

    def test_tres_municipios(self):
        grupos = {"00001": ["00003", "00002", "00001"], "00002": ["00002"]}
        municipios = {"00001": ("A", Decimal("99.9999")),
                      "00002": ("B", Decimal("50.0000")),
                      "00003": ("C", Decimal("54.2"))}
        filas = list(calcular(grupos, municipios))
        self.assertEqual(len(filas), 1)
        self.assertEqual(filas[0][6], Decimal("49.9999"))
        self.assertLess(filas[0][6], 50)

    def test_tabla(self):
        filas = list(leer(Path(__file__).with_name("amplitudes.csv")))
        self.assertEqual(len(filas), 1971)
        self.assertEqual(len({clave(f["codigo_postal"]) for f in filas}), len(filas))
        valores = []
        for f in filas:
            ids = {clave(i) for i in f["codigos_ine"].split("|")}
            self.assertEqual(len(ids), int(f["municipios"]))
            self.assertIn(f["ine_min"], ids)
            self.assertIn(f["ine_max"], ids)
            diferencia = Decimal(f["max_ftth_pct"]) - Decimal(f["min_ftth_pct"])
            self.assertEqual(diferencia, Decimal(f["amplitud_pp"]))
            valores.append(diferencia)
        self.assertEqual(valores, sorted(valores, reverse=True))
        self.assertEqual([sum(n >= x for n in valores) for x in [10, 25, 50, 75, 100]],
                         [1006, 554, 318, 238, 34])


if __name__ == "__main__":
    unittest.main()
