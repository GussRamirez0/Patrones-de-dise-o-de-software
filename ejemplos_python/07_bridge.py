"""
Patrón de Diseño: BRIDGE
Categoría: Estructural

Desacopla una abstracción de su implementación, de modo que ambas
puedan variar de forma independiente. Evita la "explosión combinatoria"
de subclases.
"""

from abc import ABC, abstractmethod


# ---------- Implementación (el "puente" hacia la API real) ----------
class APIDibujo(ABC):
    @abstractmethod
    def dibujar_circulo(self, x: int, y: int, radio: int) -> None:
        pass

    @abstractmethod
    def dibujar_cuadrado(self, x: int, y: int, lado: int) -> None:
        pass


class APIDibujoSVG(APIDibujo):
    def dibujar_circulo(self, x: int, y: int, radio: int) -> None:
        print(f'<circle cx="{x}" cy="{y}" r="{radio}" />')

    def dibujar_cuadrado(self, x: int, y: int, lado: int) -> None:
        print(f'<rect x="{x}" y="{y}" width="{lado}" height="{lado}" />')


class APIDibujoCanvas(APIDibujo):
    def dibujar_circulo(self, x: int, y: int, radio: int) -> None:
        print(f"ctx.arc({x}, {y}, {radio}, 0, 2*Math.PI); ctx.fill();")

    def dibujar_cuadrado(self, x: int, y: int, lado: int) -> None:
        print(f"ctx.fillRect({x}, {y}, {lado}, {lado});")


# ---------- Abstracción ----------
class Forma(ABC):
    def __init__(self, api: APIDibujo):
        self._api = api  # el puente hacia la implementación

    @abstractmethod
    def dibujar(self) -> None:
        pass


class Circulo(Forma):
    def __init__(self, api: APIDibujo, x: int, y: int, radio: int):
        super().__init__(api)
        self.x = x
        self.y = y
        self.radio = radio

    def dibujar(self) -> None:
        self._api.dibujar_circulo(self.x, self.y, self.radio)


class Cuadrado(Forma):
    def __init__(self, api: APIDibujo, x: int, y: int, lado: int):
        super().__init__(api)
        self.x = x
        self.y = y
        self.lado = lado

    def dibujar(self) -> None:
        self._api.dibujar_cuadrado(self.x, self.y, self.lado)


# ---------- Uso: las dos jerarquías se combinan libremente ----------
if __name__ == "__main__":
    print("=== Patrón Bridge ===\n")

    print("Mismas formas, distintas APIs de renderizado:\n")

    print("[SVG]")
    Circulo(APIDibujoSVG(), 10, 10, 5).dibujar()
    Cuadrado(APIDibujoSVG(), 0, 0, 20).dibujar()

    print("\n[Canvas]")
    Circulo(APIDibujoCanvas(), 10, 10, 5).dibujar()
    Cuadrado(APIDibujoCanvas(), 0, 0, 20).dibujar()

    # Si quisiéramos añadir un Triángulo, solo añadiríamos UNA clase.
    # Si quisiéramos añadir una API WebGL, solo añadiríamos UNA clase.
    # Sin Bridge, cada combinación nueva sería otra subclase.
