# Nombre del archivo de log
LOG_FILE = "sistema_distribuido.log"

# Función para escribir en el archivo de log
def write_log(msg):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(msg + "\n")


# Ejemplo de un sistema de archivos distribuido simple
class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.archivos = {}
    def almacenar_archivo(self, nombre_archivo, contenido):
        write_log("Almacenando archivo '{}' en nodo '{}'".format(nombre_archivo, self.nombre))
        self.archivos[nombre_archivo] = contenido

    def obtener_archivo(self, nombre_archivo):
        write_log("Buscando archivo '{}' en nodo '{}'".format(nombre_archivo, self.nombre))
        return self.archivos.get(nombre_archivo, None)

# Crear nodos
nodo_a = Nodo("A")
nodo_b = Nodo("B")
nodo_c = Nodo("C")

# Almacenar archivos en nodos
nodo_a.almacenar_archivo("archivo1.txt", "Contenido del archivo 1")
nodo_b.almacenar_archivo("archivo2.txt", "Contenido del archivo 2")
nodo_c.almacenar_archivo("archivo3.txt", "Contenido del archivo 3")

nodo_a.almacenar_archivo("error.log", "Log de errores del sistema")
nodo_b.almacenar_archivo("status.log", "Log de estado del sistema")
nodo_c.almacenar_archivo("debug.log", "Log de depuración del sistema")


# Función para obtener un archivo de cualquier nodo
def obtener_archivo_distribuido(nombre_archivo):
    for nodo in [nodo_a, nodo_b, nodo_c]:
        contenido = nodo.obtener_archivo(nombre_archivo)
        if contenido:
            # Archivo encontrado
            write_log(contenido)
            return contenido
        # Archivo no encontrado en este nodo
        else:
            write_log("Archivo no encontrado en nodo '{}'".format(nodo.nombre))
    write_log("Archivo no encontrado en nodos disponibles.")

# Obtener un archivo
(obtener_archivo_distribuido("archivo2.txt"))
(obtener_archivo_distribuido("archivo4.txt"))
