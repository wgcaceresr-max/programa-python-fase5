# =================================================================
# Nombre del estudiante: Lina Marcela Aconcha Trillos
# Cédula / Código: 1003259429
# Programa: Ingeniería Multimedia
# Universidad: Universidad Nacional Abierta y a Distancia (UNAD)
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 4: Videoteca Digital
# Código Fuente: Autoría propia
# =================================================================

def contar_titulos_destacados(catalogo, calificacion_minima, anio_limite):
    """Cuenta cuántos títulos cumplen simultáneamente con la calificación mínima y el año límite."""
    contador = 0
    for pelicula in catalogo:
        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]
        genero = pelicula[3]
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1
    return contador

def gestionar_videoteca():
    # Matriz del catálogo: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    # Se incluyen 7 títulos según los requisitos de desarrollo
    catalogo = [
        ["Duna: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["Oppenheimer", 2023, 8.6, "Drama Histórico"],
        ["Interestelar", 2014, 9.0, "Ciencia Ficción"],
        ["Spider-Man: A través del Spider-Verso", 2023, 8.9, "Animación"],
        ["El Origen", 2010, 8.8, "Suspenso"],
        ["Intensamente 2", 2024, 7.9, "Animación"],
        ["Robot Salvaje", 2024, 8.5, "Animación"]
    ]

    calificacion_umbral = 8.5
    anio_umbral = 2022

    print("=========================================================================")
    print("        CATÁLOGO DE VIDEOTECA DIGITAL - FILTRO DE POPULARIDAD")
    print("=========================================================================")
    print("Estudiante: Lina Marcela Aconcha Trillos\n")
    print(f"{'Título':<40} {'Año':<8} {'Calif.':<8} {'Género':<18}")
    print("-" * 73)

    for item in catalogo:
        print(f"{item[0]:<40} {item[1]:<8} {item[2]:<8.1f} {item[3]:<18}")

    print("-" * 73)
    total_cumplen = contar_titulos_destacados(catalogo, calificacion_umbral, anio_umbral)

    print(f"\nCriterios de búsqueda establecidos:")
    print(f"  - Calificación mínima requerida: >= {calificacion_umbral}")
    print(f"  - Año de lanzamiento mínimo:     >= {anio_umbral}")
    print(f"\nTotal de títulos que cumplen con ambos criterios: {total_cumplen} títulos.")
    print("=========================================================================")

if __name__ == "__main__":
    gestionar_videoteca()
