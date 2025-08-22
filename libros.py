import sqlite3
import os


conn = sqlite3.connect("biblioteca.db")
cursor = conn.cursor()

# Crear tabla si no existe
cursor.execute('''
CREATE TABLE IF NOT EXISTS libros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    autor TEXT NOT NULL,
    anio INTEGER NOT NULL
)
''')
conn.commit()



def agregar_libro(titulo, autor, anio):
    cursor.execute("INSERT INTO libros (titulo, autor, anio) VALUES (?, ?, ?)",
                   (titulo, autor, anio))
    conn.commit()
    print("\n Libro agregado correctamente.")


def listar_libros():
    cursor.execute("SELECT * FROM libros")
    libros = cursor.fetchall()
    if libros:
        print("\n Lista de libros:")
        print("-" * 50)
        for libro in libros:
            print(f"ID: {libro[0]} | Título: {libro[1]} | Autor: {libro[2]} | Año: {libro[3]}")
    else:
        print("\n No hay libros en la biblioteca.")


def actualizar_libro(id_libro, nuevo_titulo, nuevo_autor, nuevo_anio):
    cursor.execute("UPDATE libros SET titulo = ?, autor = ?, anio = ? WHERE id = ?",
                   (nuevo_titulo, nuevo_autor, nuevo_anio, id_libro))
    conn.commit()
    if cursor.rowcount > 0:
        print("\n Libro actualizado correctamente.")
    else:
        print("\n No se encontró un libro con ese ID.")


def eliminar_libro(id_libro):
    cursor.execute("DELETE FROM libros WHERE id = ?", (id_libro,))
    conn.commit()
    if cursor.rowcount > 0:
        print("\n Libro eliminado correctamente.")
    else:
        print("\n No se encontró un libro con ese ID.")



def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")


# ------------------------------
# Menú principal
# ------------------------------
def menu():
    """Muestra un menú de opciones para gestionar la biblioteca."""
    while True:
        limpiar_pantalla()
        print("\n=== Biblioteca Virtual ===")
        print("1. Agregar un nuevo libro")
        print("2. Listar libros")
        print("3. Actualizar libro")
        print("4. Eliminar libro")
        print("5. Salir")
        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":  # Agregar un nuevo libro
            titulo = input("Título: ")
            autor = input("Autor: ")
            anio = int(input("Año: "))
            agregar_libro(titulo, autor, anio)
            input("\nPresione Enter para continuar...")

        elif opcion == "2":  # Listar todos los libros
            listar_libros()
            input("\nPresione Enter para continuar...")

        elif opcion == "3":  # Actualizar un libro existente
            id_libro = int(input("ID del libro a actualizar: "))
            nuevo_titulo = input("Nuevo título: ")
            nuevo_autor = input("Nuevo autor: ")
            nuevo_anio = int(input("Nuevo año: "))
            actualizar_libro(id_libro, nuevo_titulo, nuevo_autor, nuevo_anio)
            input("\nPresione Enter para continuar...")

        elif opcion == "4":  # Eliminar un libro por ID
            id_libro = int(input("ID del libro a eliminar: "))
            eliminar_libro(id_libro)
            input("\nPresione Enter para continuar...")

        elif opcion == "5":  # Salir del programa
            print("\n Saliendo del programa... ¡Hasta pronto!")
            break

        else:
            print("\n Opción no válida, intente nuevamente.")
            input("\nPresione Enter para continuar...")


# ------------------------------
# Punto de entrada
# ------------------------------
if __name__ == "__main__":
    menu()
    conn.close()  # Cierra la conexión con la base de datos al finalizar
    # conn.close()  # Elimina esta línea si no tienes una variable conn definida

