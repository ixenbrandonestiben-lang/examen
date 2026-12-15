import tempfile
import unittest
from pathlib import Path

from gestion import cargar_notas, guardar_notas, promedio_estudiante, registrar_nota


class RegistroNotasTests(unittest.TestCase):
    def test_records_and_averages_grades_case_insensitively(self):
        notas = registrar_nota([], "Ana", "Matemáticas", "4.5")
        notas = registrar_nota(notas, "ana", "Ciencias", 3.5)
        self.assertEqual(promedio_estudiante(notas, "ANA"), 4)

    def test_validates_grade_and_missing_student(self):
        with self.assertRaisesRegex(ValueError, "entre 0 y 5"):
            registrar_nota([], "Ana", "Ciencias", 6)
        with self.assertRaisesRegex(ValueError, "No hay calificaciones"):
            promedio_estudiante([], "Ana")

    def test_persists_notes_as_json(self):
        with tempfile.TemporaryDirectory() as directorio:
            ruta = Path(directorio) / "notas.json"
            notas = registrar_nota([], "Ana", "Ciencias", 5)
            guardar_notas(notas, ruta)
            self.assertEqual(cargar_notas(ruta), notas)


if __name__ == "__main__":
    unittest.main()
