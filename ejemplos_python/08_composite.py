"""
Patrón de Diseño: COMPOSITE
Categoría: Estructural

Permite tratar de manera uniforme a objetos individuales (hojas) y
a composiciones de esos objetos (compuestos). Ideal para estructuras
en árbol como sistemas de archivos, menús anidados o jerarquías
organizacionales.
"""

from abc import ABC, abstractmethod


class ComponenteFS(ABC):
    """Interfaz común para hojas y compuestos."""
    def __init__(self, nombre: str):
        self.nombre = nombre

    @abstractmethod
    def tamano(self) -> int:
        pass

    @abstractmethod
    def mostrar(self, nivel: int = 0) -> None:
        pass


# ---------- Hoja ----------
class Archivo(ComponenteFS):
    def __init__(self, nombre: str, tamano_bytes: int):
        super().__init__(nombre)
        self._tamano = tamano_bytes

    def tamano(self) -> int:
        return self._tamano

    def mostrar(self, nivel: int = 0) -> None:
        print("  " * nivel + f"📄 {self.nombre} ({self._tamano} bytes)")


# ---------- Compuesto ----------
class Carpeta(ComponenteFS):
    def __init__(self, nombre: str):
        super().__init__(nombre)
        self._hijos: list[ComponenteFS] = []

    def agregar(self, componente: ComponenteFS) -> None:
        self._hijos.append(componente)

    def remover(self, componente: ComponenteFS) -> None:
        self._hijos.remove(componente)

    def tamano(self) -> int:
        # El tamaño de una carpeta es la suma de sus hijos (recursivo)
        return sum(hijo.tamano() for hijo in self._hijos)

    def mostrar(self, nivel: int = 0) -> None:
        print("  " * nivel + f"📁 {self.nombre}/ ({self.tamano()} bytes)")
        for hijo in self._hijos:
            hijo.mostrar(nivel + 1)


# ---------- Uso ----------
if __name__ == "__main__":
    print("=== Patrón Composite ===\n")

    # Construimos un árbol de archivos y carpetas
    raiz = Carpeta("Documentos")
    raiz.agregar(Archivo("informe.pdf", 1500))

    fotos = Carpeta("Fotos")
    fotos.agregar(Archivo("playa.jpg", 4500))
    fotos.agregar(Archivo("ciudad.jpg", 3200))

    vacaciones = Carpeta("Vacaciones2025")
    vacaciones.agregar(Archivo("video1.mp4", 25000))
    vacaciones.agregar(Archivo("video2.mp4", 18000))
    fotos.agregar(vacaciones)  # carpeta dentro de carpeta

    raiz.agregar(fotos)
    raiz.agregar(Archivo("notas.txt", 100))

    # Tratamos hojas y compuestos de la misma forma
    raiz.mostrar()

    print(f"\nTamaño total de Documentos: {raiz.tamano()} bytes")
    print(f"Tamaño total de Fotos:      {fotos.tamano()} bytes")
