from gestion import (
    cargar_notas,
    guardar_notas,
    promedio_estudiante,
    registrar_nota,
)


def main(input_fn=input, print_fn=print):
    while True:
        print_fn("\nRegistro de calificaciones")
        print_fn("1. Registrar nota  2. Listar notas  3. Consultar promedio  4. Salir")
        opcion = input_fn("Opción: ").strip()
        try:
            notas = cargar_notas()
            if opcion == "1":
                notas = registrar_nota(
                    notas,
                    input_fn("Estudiante: "),
                    input_fn("Asignatura: "),
                    input_fn("Calificación (0-5): "),
                )
                guardar_notas(notas)
                print_fn("Calificación guardada.")
            elif opcion == "2":
                if not notas:
                    print_fn("Aún no hay calificaciones.")
                for nota in notas:
                    print_fn(
                        f"{nota['estudiante']} | {nota['asignatura']} | "
                        f"{nota['calificacion']:.2f}"
                    )
            elif opcion == "3":
                estudiante = input_fn("Estudiante: ")
                promedio = promedio_estudiante(notas, estudiante)
                print_fn(f"Promedio de {estudiante}: {promedio:.2f}/5")
            elif opcion == "4":
                return
            else:
                print_fn("Opción inválida. Elige un número del 1 al 4.")
        except (ValueError, OSError) as error:
            print_fn(f"No se pudo completar la operación: {error}")


if __name__ == "__main__":
    main()
