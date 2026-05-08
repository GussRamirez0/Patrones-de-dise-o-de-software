"""
Patrón de Diseño: SINGLETON
Categoría: Creacional

Garantiza que una clase tenga una única instancia durante toda la
ejecución del programa, y proporciona un punto global de acceso a ella.
"""


class ConfiguracionApp:
    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            # Inicialización solo la primera vez que se crea
            cls._instancia._datos = {
                "db_host": "localhost",
                "db_port": 5432,
                "modo_debug": False
            }
        return cls._instancia

    def get(self, clave: str):
        return self._datos.get(clave)

    def set(self, clave: str, valor):
        self._datos[clave] = valor

    def todo(self) -> dict:
        return dict(self._datos)


# ---------- Uso ----------
if __name__ == "__main__":
    print("=== Patrón Singleton ===\n")

    config1 = ConfiguracionApp()
    config2 = ConfiguracionApp()

    print("¿Misma instancia?", config1 is config2)  # True

    # Modificamos la configuración a través de config1
    config1.set("modo_debug", True)
    config1.set("db_host", "produccion.miapp.com")

    # Pero el cambio se ve en config2 porque ¡es la misma instancia!
    print("modo_debug visto desde config2:", config2.get("modo_debug"))
    print("db_host visto desde config2:   ", config2.get("db_host"))

    # Incluso una nueva variable apunta al mismo objeto
    config3 = ConfiguracionApp()
    print("config3 también es la misma:", config3 is config1)
    print("Configuración actual:", config3.todo())
