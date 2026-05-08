"""
Patrón de Diseño: ABSTRACT FACTORY
Categoría: Creacional

Proporciona una interfaz para crear familias completas de objetos
relacionados sin especificar las clases concretas.

NOTA: El enunciado decía "Abstract Builder", pero ese patrón no existe en
el catálogo GoF. El nombre correcto es Abstract Factory.
"""

from abc import ABC, abstractmethod


# ---------- Productos abstractos ----------
class Boton(ABC):
    @abstractmethod
    def renderizar(self) -> None:
        pass


class CuadroDialogo(ABC):
    @abstractmethod
    def mostrar(self) -> None:
        pass


# ---------- Familia "Claro" ----------
class BotonClaro(Boton):
    def renderizar(self) -> None:
        print("Botón claro renderizado (fondo blanco, texto negro)")


class CuadroDialogoClaro(CuadroDialogo):
    def mostrar(self) -> None:
        print("Diálogo claro mostrado")


# ---------- Familia "Oscuro" ----------
class BotonOscuro(Boton):
    def renderizar(self) -> None:
        print("Botón oscuro renderizado (fondo negro, texto blanco)")


class CuadroDialogoOscuro(CuadroDialogo):
    def mostrar(self) -> None:
        print("Diálogo oscuro mostrado")


# ---------- Fábrica abstracta ----------
class FabricaUI(ABC):
    @abstractmethod
    def crear_boton(self) -> Boton:
        pass

    @abstractmethod
    def crear_dialogo(self) -> CuadroDialogo:
        pass


# ---------- Fábricas concretas ----------
class FabricaUIClaro(FabricaUI):
    def crear_boton(self) -> Boton:
        return BotonClaro()

    def crear_dialogo(self) -> CuadroDialogo:
        return CuadroDialogoClaro()


class FabricaUIOscuro(FabricaUI):
    def crear_boton(self) -> Boton:
        return BotonOscuro()

    def crear_dialogo(self) -> CuadroDialogo:
        return CuadroDialogoOscuro()


# ---------- Cliente ----------
def construir_pantalla(fabrica: FabricaUI) -> None:
    boton = fabrica.crear_boton()
    dialogo = fabrica.crear_dialogo()
    boton.renderizar()
    dialogo.mostrar()


# ---------- Uso ----------
if __name__ == "__main__":
    print("=== Patrón Abstract Factory ===\n")

    print("Tema claro:")
    construir_pantalla(FabricaUIClaro())

    print("\nTema oscuro:")
    construir_pantalla(FabricaUIOscuro())
