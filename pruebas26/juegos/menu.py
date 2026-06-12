

def promedio_valoraciones(coleccion):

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

    reporte = {
        "Libros": round(sum(libros) / len(libros), 2) if libros else 0,
        "Películas": round(sum(peliculas) / len(peliculas), 2) if peliculas else 0,
        "Música": round(sum(musica) / len(musica), 2) if musica else 0
    }

    print("\n--- PROMEDIO DE VALORACIONES ---")
    print("Libros:", reporte["Libros"])
    print("Películas:", reporte["Películas"])
    print("Música:", reporte["Música"])

    os.makedirs("reports", exist_ok=True)

    with open("reports/promedio_valoraciones.json", "w", encoding="utf-8") as archivo:
        json.dump(reporte, archivo, indent=4, ensure_ascii=False)

    print("\nReporte guardado en reports/promedio_valoraciones.json")



def menu_principal():

    

        print("\n===========================================")
        print("        Administrador de Colección")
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
        print("===========================================")

      