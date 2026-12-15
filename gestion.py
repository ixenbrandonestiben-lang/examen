import json
import math
from pathlib import Path


ARCHIVO_NOTAS = Path(__file__).with_name("notas.json")


def cargar_notas(ruta=ARCHIVO_NOTAS):
    try:
        with Path(ruta).open(encoding="utf-8") as archivo:
            notas = json.load(archivo)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        raise ValueError("El archivo de notas no contiene JSON válido.") from error
    if not isinstance(notas, list):
        raise ValueError("El archivo de notas debe contener una lista.")
    return notas


def guardar_notas(notas, ruta=ARCHIVO_NOTAS):
    ruta = Path(ruta)
    temporal = ruta.with_suffix(ruta.suffix + ".tmp")
    with temporal.open("w", encoding="utf-8") as archivo:
        json.dump(notas, archivo, ensure_ascii=False, indent=2)
        archivo.write("\n")
    temporal.replace(ruta)


def registrar_nota(notas, estudiante, asignatura, calificacion):
    estudiante = _texto(estudiante, "estudiante")
    asignatura = _texto(asignatura, "asignatura")
    try:
        valor = float(calificacion)
    except (TypeError, ValueError) as error:
        raise ValueError("La calificación debe ser un número entre 0 y 5.") from error
    if not math.isfinite(valor) or not 0 <= valor <= 5:
        raise ValueError("La calificación debe ser un número entre 0 y 5.")
    nueva = {
        "estudiante": estudiante,
        "asignatura": asignatura,
        "calificacion": valor,
    }
    return [*notas, nueva]


def promedio_estudiante(notas, estudiante):
    estudiante = _texto(estudiante, "estudiante").casefold()
    calificaciones = [
        nota["calificacion"] for nota in notas
        if nota["estudiante"].casefold() == estudiante
    ]
    if not calificaciones:
        raise ValueError("No hay calificaciones para ese estudiante.")
    return sum(calificaciones) / len(calificaciones)


def _texto(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"El campo {campo} no puede estar vacío.")
    return valor.strip()
