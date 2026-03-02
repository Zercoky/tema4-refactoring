"""
Programa para la gestión de notas de alumnos.
Autor: Zercoky
Fecha: 02 de marzo de 2026
"""

def calcular_media(nota1, nota2, nota3):
    """Calcula la media aritmética de tres notas."""
    return (nota1 + nota2 + nota3) / 3

def obtener_calificacion(media):
    """Determina la calificación cualitativa según la nota media."""
    if media >= 9:
        return "Sobresaliente"
    elif media >= 7:
        return "Notable"
    elif media >= 5:
        return "Aprobado"
    else:
        return "Suspenso"

def mostrar_expediente(nombre, n1, n2, n3):
    """Muestra los datos del alumno y su resultado final."""
    media = calcular_media(n1, n2, n3) 
    print(f"Alumno: {nombre}")
    print(f"Nota 1: {n1} | Nota 2: {n2} | Nota 3: {n3}")
    print(f"Media: {media:.2f}")
    print(f"Resultado: {obtener_calificacion(media)}")
    print("-" * 15)

def main():
    mostrar_expediente("Ana García", 8, 7, 9)
    mostrar_expediente("Luis Pérez", 4, 5, 3)
    mostrar_expediente("Marta Gómez", 6, 7, 5)

if __name__ == "__main__":
    main()