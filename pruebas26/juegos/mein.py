import json
import os

ARCHIVO_DB = "coleccion.json"

def cargar_datos():
    """Carga los datos desde el archivo JSON."""
    if os.path.exists(ARCHIVO_DB):
        with open(ARCHIVO_DB, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    return []

def guardar_datos(coleccion):
    """Guarda los datos en el archivo JSON."""
    with open(ARCHIVO_DB, "w", encoding="utf-8") as archivo:
        json.dump(coleccion, archivo, indent=4, ensure_ascii=False)

def agregar_elemento(coleccion):
    print("\\n--- AÑADIR UN NUEVO ELEMENTO ---")
    tipo = input("Categoría (Libro / Pelicula / Musica): ").strip().capitalize()
    titulo = input("Título: ").strip()
    autor = input("Autor / Artista / Director: ").strip()
    genero = input("Género: ").strip()

    while True:
        try:
            valoracion = float(input("Valoración (1 a 5): "))
            if 1 <= valoracion <= 5:
                break
            print("Debe ser un número entre 1 y 5.")
        except ValueError:
            print("Entrada inválida. Introduce un número.")

    nuevo = {
        "tipo": tipo,
        "titulo": titulo,
        "autor": autor,
        "genero": genero,
        "valoracion": valoracion
    }

    coleccion.append(nuevo)
    print(f"¡'{titulo}' añadido con éxito!")

def mostrar_coleccion(coleccion):
    if not coleccion:
        print("\\nLa colección está vacía.")
        return False

    print("\\n--- TODOS LOS ELEMENTOS ---")
    for i, item in enumerate(coleccion, 1):
        print(f"{i}. [{item['tipo']}] '{item['titulo']}' por {item['autor']} | Género: {item['genero']} | Nota: {item['valoracion']}⭐")
    return True

def buscar_elemento(coleccion):
    if not coleccion:
        print("\\nLa colección está vacía.")
        return

    busqueda = input("Introduce título, autor o género: ").strip().lower()

    resultados = [
        i for i in coleccion
        if busqueda in i['titulo'].lower()
        or busqueda in i['autor'].lower()
        or busqueda in i['genero'].lower()
    ]

    if resultados:
        for item in resultados:
            print(f"[{item['tipo']}] {item['titulo']} - {item['autor']} ({item['valoracion']}⭐)")
    else:
        print("No se encontraron coincidencias.")

def editar_elemento(coleccion):
    if not mostrar_coleccion(coleccion):
        return

    try:
        indice = int(input("Número a editar: ")) - 1

        if 0 <= indice < len(coleccion):
            item = coleccion[indice]

            nuevo_titulo = input(f"Título [{item['titulo']}]: ").strip()
            if nuevo_titulo:
                item['titulo'] = nuevo_titulo

            nuevo_autor = input(f"Autor [{item['autor']}]: ").strip()
            if nuevo_autor:
                item['autor'] = nuevo_autor

            nuevo_genero = input(f"Género [{item['genero']}]: ").strip()
            if nuevo_genero:
                item['genero'] = nuevo_genero

            nueva_val = input(f"Valoración [{item['valoracion']}]: ").strip()
            if nueva_val:
                item['valoracion'] = float(nueva_val)

            print("Elemento actualizado correctamente.")
        else:
            print("Número fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

def eliminar_elemento(coleccion):
    if not mostrar_coleccion(coleccion):
        return

    try:
        indice = int(input("Número a eliminar: ")) - 1

        if 0 <= indice < len(coleccion):
            eliminado = coleccion.pop(indice)
            print(f"'{eliminado['titulo']}' eliminado correctamente.")
        else:
            print("Número fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

def ver_por_categoria(coleccion):
    cat = input("Categoría (Libro / Pelicula / Musica): ").strip().capitalize()

    filtrados = [i for i in coleccion if i["tipo"] == cat]

    if filtrados:
        for item in filtrados:
            print(f"{item['titulo']} - {item['autor']} ({item['valoracion']}⭐)")
    else:
        print("No hay elementos en esa categoría.")

def promedio_valoraciones(coleccion):
    if not coleccion:
        print("\\nLa colección está vacía.")
        return

    libros = []
    peliculas = []
    musica = []

    for item in coleccion:
        if item["tipo"].lower() == "libro":
            libros.append(item["valoracion"])
        elif item["tipo"].lower() == "pelicula":
            peliculas.append(item["valoracion"])
        elif item["tipo"].lower() == "musica":
            musica.append(item["valoracion"])

    promedios = {
        "Libros": round(sum(libros) / len(libros), 2) if libros else 0,
        "Películas": round(sum(peliculas) / len(peliculas), 2) if peliculas else 0,
        "Música": round(sum(musica) / len(musica), 2) if musica else 0
    }

    print("\\n===== PROMEDIO DE VALORACIONES =====")
    print(f"Libros: {promedios['Libros']}")
    print(f"Películas: {promedios['Películas']}")
    print(f"Música: {promedios['Música']}")

    os.makedirs("reports", exist_ok=True)

    with open("promedio_valoraciones.json", "w", encoding="utf-8") as archivo:
        json.dump(promedios, archivo, indent=4, ensure_ascii=False)

    print("\\nReporte guardado en promedio_valoraciones.json")

def menu_principal():
    coleccion = cargar_datos()

    while True:
        print("\\n===========================================")
        print("Administrador de Colección")
        print("===========================================")
        print("1. Añadir un Nuevo Elemento")
        print("2. Ver Todos los Elementos")
        print("3. Buscar un Elemento")
        print("4. Editar un Elemento")
        print("5. Eliminar un Elemento")
        print("6. Ver Elementos por Categoría")
        print("7. Promedio de Valoraciones")
        print("8. Guardar y Cargar Colección")
        print("9. Salir")

        opcion = input("Selecciona una opción (1-9): ").strip()

        if opcion == "1":
            agregar_elemento(coleccion)
        elif opcion == "2":
            mostrar_coleccion(coleccion)
        elif opcion == "3":
            buscar_elemento(coleccion)
        elif opcion == "4":
            editar_elemento(coleccion)
        elif opcion == "5":
            eliminar_elemento(coleccion)
        elif opcion == "6":
            ver_por_categoria(coleccion)
        elif opcion == "7":
            promedio_valoraciones(coleccion)
        elif opcion == "8":
            sub = input("A = Guardar | B = Recargar: ").upper()

            if sub == "A":
                guardar_datos(coleccion)
                print("Colección guardada.")
            elif sub == "B":
                coleccion = cargar_datos()
                print("Colección recargada.")
        elif opcion == "9":
            guardar_datos(coleccion)
            print("¡Gracias por usar el programa!")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    menu_principal()