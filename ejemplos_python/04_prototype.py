"""
Patrón de Diseño: PROTOTYPE
Categoría: Creacional

Permite crear nuevos objetos clonando un prototipo existente,
en lugar de construirlos desde cero.
"""

import copy
from abc import ABC, abstractmethod


class Prototipo(ABC):
    @abstractmethod
    def clonar(self):
        pass


class DocumentoPlantilla(Prototipo):
    def __init__(self, titulo: str, contenido: str, autor: str, etiquetas: list):
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor
        self.etiquetas = etiquetas

    def clonar(self):
        # deepcopy clona también la lista de etiquetas (evita que
        # cambiarla en el clon afecte al original)
        return copy.deepcopy(self)

    def __str__(self):
        return f"'{self.titulo}' por {self.autor} - tags: {self.etiquetas}"


# ---------- Uso ----------
if __name__ == "__main__":
    print("=== Patrón Prototype ===\n")

    # Plantilla base costosa de armar
    plantilla_examen = DocumentoPlantilla(
        titulo="Examen Parcial - Plantilla",
        contenido="Pregunta 1...\nPregunta 2...\nPregunta 3...",
        autor="Profesor X",
        etiquetas=["examen", "parcial", "borrador"]
    )

    # En lugar de crear cada examen desde cero, clonamos la plantilla
    examen_grupo_a = plantilla_examen.clonar()
    examen_grupo_a.titulo = "Examen Parcial - Grupo A"
    examen_grupo_a.etiquetas.append("grupoA")

    examen_grupo_b = plantilla_examen.clonar()
    examen_grupo_b.titulo = "Examen Parcial - Grupo B"
    examen_grupo_b.etiquetas.append("grupoB")

    print("Plantilla original:", plantilla_examen)
    print("Clon Grupo A:      ", examen_grupo_a)
    print("Clon Grupo B:      ", examen_grupo_b)

    # Verificación: las etiquetas del original NO se modificaron
    print("\n¿Plantilla intacta?",
          plantilla_examen.etiquetas == ["examen", "parcial", "borrador"])
