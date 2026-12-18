from pathlib import Path
import sys
import unittest
import tempfile
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from analisis_corpus_slr import cargar_datos, calcular, ejecutar

class TestCorpus(unittest.TestCase):
    def setUp(self):
        self.csv = ROOT / "datos" / "corpus_40_estudios_corregido.csv"
        self.df = cargar_datos(self.csv)

    def test_integridad(self):
        self.assertEqual(len(self.df), 40)
        self.assertEqual(int(self.df["doi_formato_correcto"].sum()), 40)
        self.assertFalse(self.df["id"].duplicated().any())
        self.assertFalse(self.df["doi"].duplicated().any())

    def test_doi_corregido_y_original_conservado(self):
        fila = self.df.loc[self.df["id"] == "[25]", "doi"].iloc[0]
        self.assertEqual(fila, "10.62486/latia2024104")
        original = pd.read_csv(ROOT / "datos" / "corpus_40_estudios_original.csv")
        self.assertEqual(original.loc[original["id"] == "[25]", "doi"].iloc[0], "10.62486/latia2024103")

    def test_resultados_poster(self):
        anios, temas, herramientas, _ = calcular(self.df)
        self.assertEqual(dict(zip(anios.anio, anios.estudios)), {2023:4, 2024:13, 2025:16, 2026:7})
        self.assertEqual(temas.estudios.tolist(), [10]*4)
        self.assertEqual(herramientas.estudios.tolist(), [18,15,11,3,2,2,1])

    def test_rechazo_de_duplicados(self):
        with tempfile.TemporaryDirectory() as tmp:
            datos = pd.read_csv(self.csv)
            ruta = Path(tmp) / "duplicado.csv"
            pd.concat([datos, datos.iloc[:1]], ignore_index=True).to_csv(ruta, index=False)
            with self.assertRaisesRegex(ValueError, "duplicados"):
                cargar_datos(ruta)

    def test_ejecucion_completa(self):
        with tempfile.TemporaryDirectory() as tmp:
            destino = Path(tmp)
            resumen = ejecutar(self.csv, destino)
            self.assertEqual(resumen["registros"], 40)
            for nombre in ["tabla_anios.csv", "tabla_temas.csv", "tabla_herramientas.csv",
                           "tabla_anio_tema.csv", "corpus_40_estudios_procesado.csv",
                           "resumen_auditoria.json", "fig1_estudios_por_anio.png",
                           "fig2_herramientas_ia.pdf", "fig3_anio_y_tema.png"]:
                self.assertTrue((destino / nombre).is_file(), nombre)

if __name__ == "__main__":
    unittest.main()
