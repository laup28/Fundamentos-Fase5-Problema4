#Una videoteca digital almacena información de su catálogo en una matriz con el siguiente formato:
#[Título, Año de lanzamiento, Calificación (1 a 10), Género]
#Se requiere identificar cuántos títulos cumplen con ciertos criterios de popularidad y actualidad.
import time

def contar_titulos(matriz_catalogo, umbral_calificacion, anio_limite):

    total_titulos = 0

    for pelicula in matriz_catalogo:
        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]
        genero = pelicula[3]

        if calificacion >= umbral_calificacion and anio >= anio_limite:
            total_titulos +=1
            print(f"Pelicula Incluida: {titulo} ({anio}) | Nota: {calificacion} | Genero: {genero}")

    return total_titulos


def main():
    print("*********************************")
    print("* SISTEMA DE BUSQUEDA VIDEOTECA *")
    print("*********************************")

    #Matriz con titulos de peliculas

    catalogo =[
        ["Interstellar", 2010, 8.8, "Ciencia ficción"],
        ["Avatar: The wsy of water", 2022, 7.6, "Acción/Fantasía"],
        ["Son como niños", 2010, 6.0, "Comedia"],
        ["Titanic", 1997, 7.9, "Romance/Drama"],
        ["La casa del lago", 2006, 6.8, "Romance/Fantasía"],
        ["Una esposa de mentira", 2011, 6.4, "Comedia/Romance"],
        ["Iron Man 2", 2010, 7.0, "Acción/Ciencia Ficción"],
        ["La era de hielo", 2002, 7.5, "Animación/Aventura"],
        ["Toy Story", 1995, 8.3, "Animación/Infantil"],
        ["Matrix", 1999, 8.7, "Acción"]
    ]

    #Solicitamos al usuario los criterios de busqueda

    print("\nIngrese los criterios para filtrar las peliculas: ")

    while True:
        try:
            umbral = float(input("\n- Seleccione la calificacion minima (1.0 a 10.0): "))
            if 1.0 <= umbral <= 10.0:
                break
            else:
                print("Error: La calificacion debe estar entre 1.0 y 10.0. Intente nuevamente.")
        except ValueError:
            print("Error: Entrada no valida. Por favor ingrese un numero (eje: 8.5).")

    while True:
        try:
            anio_minimo = int(input("\n- Seleccione el año limite de estreno (eje: 2010): "))
            if anio_minimo >= 1900:
                break
            else:
                print("Error: El año debe ser mayor o igual a 1900. Intente nuevamente.")
        except ValueError:
            print("Error: Entrada no valida. Por favor ingrese el año en numero (eje: 2010).")

    #Llamamos la funcion para contar las peliculas
    print("\nRevisando el catalogo....")
    time.sleep(1.5)
    resultado_conteo = contar_titulos(catalogo, umbral, anio_minimo)

    print("\nCargando resultados...")
    time.sleep(1.0)

    #Mostramos el resultado final en pantalla
    print("\n******************************************************")
    print(f"Total de titulos que cumplen con los criterios: {resultado_conteo}")
    print("*******************************************************")

if __name__ == "__main__":
    main()