"""
Patrón de Diseño: BUILDER
Categoría: Creacional

Construye objetos complejos paso a paso, separando la construcción
del objeto de su representación final.
"""


class Computadora:
    def __init__(self):
        self.cpu = None
        self.ram = None
        self.almacenamiento = None
        self.tarjeta_grafica = None
        self.sistema_operativo = None

    def __str__(self):
        return (f"PC[CPU={self.cpu}, RAM={self.ram}GB, "
                f"Disco={self.almacenamiento}, GPU={self.tarjeta_grafica}, "
                f"SO={self.sistema_operativo}]")


class ComputadoraBuilder:
    def __init__(self):
        self._pc = Computadora()

    def con_cpu(self, cpu: str):
        self._pc.cpu = cpu
        return self  # permite encadenar llamadas

    def con_ram(self, gb: int):
        self._pc.ram = gb
        return self

    def con_almacenamiento(self, almacenamiento: str):
        self._pc.almacenamiento = almacenamiento
        return self

    def con_gpu(self, gpu: str):
        self._pc.tarjeta_grafica = gpu
        return self

    def con_so(self, so: str):
        self._pc.sistema_operativo = so
        return self

    def construir(self) -> Computadora:
        return self._pc


# ---------- Uso (interfaz fluida) ----------
if __name__ == "__main__":
    print("=== Patrón Builder ===\n")

    pc_gamer = (ComputadoraBuilder()
                .con_cpu("Ryzen 9")
                .con_ram(32)
                .con_almacenamiento("1TB SSD")
                .con_gpu("RTX 4080")
                .con_so("Windows 11")
                .construir())
    print("PC Gamer:", pc_gamer)

    pc_oficina = (ComputadoraBuilder()
                  .con_cpu("Core i5")
                  .con_ram(8)
                  .con_almacenamiento("256GB SSD")
                  .con_so("Ubuntu")
                  .construir())  # sin GPU dedicada
    print("PC Oficina:", pc_oficina)

    pc_servidor = (ComputadoraBuilder()
                   .con_cpu("Xeon E5")
                   .con_ram(64)
                   .con_almacenamiento("4TB HDD + 512GB SSD")
                   .con_so("CentOS")
                   .construir())
    print("PC Servidor:", pc_servidor)
